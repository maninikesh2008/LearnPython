import pandas as pd

# Example log data based on your format
log_data = """
user1, info, login 2023-10-27 09:15:00
user2, info, login 2023-10-27 09:30:00
user1, info, logout 2023-10-27 17:45:00
user2, info, logout 2023-10-27 18:00:00
"""

def parse_log_data(data):
    parsed_rows = []
    # Split by lines and iterate
    for line in data.strip().split('\n'):
        # Split by comma to get user, info, and the action+time part
        parts = [p.strip() for p in line.split(',')]
        user = parts[0]
        
        # Split the third part "login 2023-..." into ["login", "2023-..."]
        action_and_time = parts[2].split(' ', 1)
        action = action_and_time[0]
        timestamp = pd.to_datetime(action_and_time[1])
        
        parsed_rows.append({'user': user, 'action': action, 'timestamp': timestamp})
    
    df = pd.DataFrame(parsed_rows)
    
    # Separate logins and logouts
    logins = df[df['action'] == 'login'].rename(columns={'timestamp': 'login_time'})
    logouts = df[df['action'] == 'logout'].rename(columns={'timestamp': 'logout_time'})
    
    # Merge on user to get a single row per session
    result = pd.merge(logins[['user', 'login_time']], 
                      logouts[['user', 'logout_time']], 
                      on='user')
    
    # Calculate duration
    result['duration'] = result['logout_time'] - result['login_time']
    return result

# Execute and print
df_sessions = parse_log_data(log_data)
print(df_sessions)
