from pathlib import Path
import requests
from datetime import datetime
import config
import argparse
import sys

def get_arguments():
    parser=argparse.ArgumentParser(description="Website Status Checker")
    parser.add_argument(
        "--file",
        type=str,
        help="path to the file containing list of websites to monitor",
        default=config.INPUT_FILE
    )


    parser.add_argument(
        "--verbose",
        action="store_true",
        help="show detailed output for each website"

    )

    parser.add_argument(
        "--log",
        type=str,
        default=config.LOG_FILE,
        help="path to the log file"
    )
    parser.add_argument(
        "--website",
        type=str,
        help="url of the website to check"
    )

    return parser.parse_args()




def load_websites(file_path):
    if not Path(file_path).exists():
        print("file path does not exist")
        sys.exit(1)
    content=Path(file_path).read_text()
    websites=content.splitlines()
    return websites

def save_result(file_path,result):
    file.write(result)
    

def check_websites():
    """
    Deprecated function. Preserved for reference.
    
    timestamp=datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    start_header = f"\n--- Run Started: {timestamp} ---\n"
    print(start_header)
                        
    websites=load_websites()
    with open(config.LOG_FILE,'a') as file:
        save_result(file, start_header)
        for website in websites:
            response_time=""
            if not website.strip():
                continue
            try:
                response=requests.get(website,timeout=config.TIMEOUT)
                if response.status_code==200:
                    status= "UP"
                    response_time=f" - {round(response.elapsed.total_seconds(), 2)}s"
                else:
                    status="ISSUE"

            except requests.RequestException:
                status="DOWN"
        
            result=f"{website} -> {status}{response_time}\n"
            print(result.strip())
            save_result(file,result)
    """
    pass

def check_website(url):
    try:    
        response=requests.get(url,timeout=config.TIMEOUT)
        if response.status_code==200:
            return "UP",response.elapsed.total_seconds()
        else:
            return "ISSUE",None
    except requests.exceptions.Timeout:
        print("timeout")
        return "DOWN",None
    except requests.exceptions.ConnectionError:
        print("connection error (domain does not exist)")
        return "DOWN",None
    except requests.exceptions.MissingSchema:
        print("invalid url")
        return "DOWN",None
    except requests.exceptions.InvalidURL:
        print("invalid url")
        return "DOWN",None
    except requests.RequestException:
        print("unexpected error")
        return "DOWN",None

def log_result(result,log_file_path):
    with open(log_file_path,'a') as file:
        file.write(result)

if __name__=="__main__":
    args=get_arguments()
    
    total_checked = 0
    status_counts = {
    "UP": 0,
    "DOWN": 0,
    "TIMEOUT": 0,
    "INVALID URL": 0,
    "ISSUE": 0
    }


    timestamp=datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    start_header = f"\n--- Run Started: {timestamp} ---\n"
    print(start_header)
    log_result(start_header,args.log)
    if args.website:
        websites = [args.website]
    else:
        websites = load_websites(args.file)
    """ changing them to set removes duplicates then we change it back to list
    and then we sort alphavbetically"""
    non_duplicated=sorted(list(set(websites)))

    for website in non_duplicated:
        status,response_time=check_website(website)
        if args.verbose:
            check_time = datetime.now().strftime("%H:%M:%S")
            time_info = f" (Response Time: {round(response_time, 2)}s)" if response_time else " (Response Time: N/A)"
            result = f"[{check_time}] {website} -> {status}{time_info}\n"
        else:
            time_str = ""
            if response_time:
                time_str = f" - {round(response_time, 2)}s"
            result = f"{website} -> {status}{time_str}\n"
        print(result.strip())   
        total_checked+=1
        status_counts[status]+=1
        log_result(result,args.log)


    total_down = status_counts["DOWN"] + status_counts["TIMEOUT"] + status_counts["INVALID URL"]

    summary=f"""
    --- Summary ---
    Total websites checked: {total_checked}
    Total UP: {status_counts['UP']}
    Total DOWN: {total_down}
    --- End of Run ---
    """
    print(summary)
    log_result(summary,args.log)
