import pandas as pd

# Sample log data (including a user logged in under 5 minutes)
log_data = """
user1, info, login 2023-10-27 09:15:00
user2, info, login 2023-10-27 09:30:00
user3, info, login 2023-10-27 10:00:00
user3, info, logout 2023-10-27 10:03:00
user1, info, logout 2023-10-27 17:45:00
user2, info, logout 2023-10-27 18:00:00
"""

def get_long_sessions(data):
    parsed_rows = []
    for line in data.strip().split('\n'):
        parts = [p.strip() for p in line.split(',')]
        user = parts[0]
        action_and_time = parts[2].split(' ', 1)
        action = action_and_time[0]
        timestamp = pd.to_datetime(action_and_time[1])
        parsed_rows.append({'user': user, 'action': action, 'timestamp': timestamp})
    
    df = pd.DataFrame(parsed_rows)
    
    logins = df[df['action'] == 'login'].rename(columns={'timestamp': 'login_time'})
    logouts = df[df['action'] == 'logout'].rename(columns={'timestamp': 'logout_time'})
    
    result = pd.merge(logins[['user', 'login_time']], logouts[['user', 'logout_time']], on='user')
    result['duration'] = result['logout_time'] - result['login_time']
    
    # ----------------------------------------------------
    # NEW CODE: Filter for sessions greater than 5 minutes
    # ----------------------------------------------------
    five_minutes = pd.Timedelta(minutes=5)
    long_sessions = result[result['duration'] > five_minutes]
    
    return long_sessions[['user', 'duration']]

# Execute and view results
long_users_df = get_long_sessions(log_data)
print(long_users_df)
