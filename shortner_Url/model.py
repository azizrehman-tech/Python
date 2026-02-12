import sqlite3 
from datetime import datetime, timedelta
DB_NAME="database.db"

def init_db():
    with sqlite3.connect(DB_NAME) as conn:
        conn.execute('''CREATE TABLE IF NOT EXISTS url(
                  id INTEGER PRIMARY KEY AUTOINCREMENT,
                  original_url TEXT NOT NULL,
                  short_code TEXT UNIQUE NOT NULL,
                  visit_count INTEGER DEFAULT 0,
                  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                  )
                ''')
        
        # Add created_at column if it doesn't exist
        try:
            conn.execute('ALTER TABLE url ADD COLUMN created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP')
        except:
            pass  # Column already exists
        
        conn.commit()
        
def insert_url(original_url,short_code):
    with sqlite3.connect(DB_NAME) as conn:
        conn.execute('''INSERT INTO url(original_url,short_code,created_at)
                     VALUES(?,?,datetime('now'))''',(original_url,short_code))
        conn.commit()
        
def get_url(short_code):
    with sqlite3.connect(DB_NAME) as conn:
        cur=conn.execute('''SELECT * FROM url WHERE short_code=?''',(short_code,))
        return cur.fetchone()

def increment_url(short_code):
    with sqlite3.connect(DB_NAME) as conn:
        conn.execute('''UPDATE url SET visit_count=visit_count+1
                     WHERE short_code=?''',(short_code,))
        conn.commit()
def get_all_url():
    with sqlite3.connect(DB_NAME) as conn:
        cur=conn.execute('''SELECT original_url,short_code,visit_count,created_at FROM url 
                         ORDER by id DESC''')
        return cur.fetchall()

def delete_multiple_urls(short_codes):
    with sqlite3.connect(DB_NAME) as conn:
        placeholders = ','.join('?' * len(short_codes))
        conn.execute(f'''DELETE FROM url WHERE short_code IN ({placeholders})''', short_codes)
        conn.commit()

def search_urls(query):
    with sqlite3.connect(DB_NAME) as conn:
        search_term = f'%{query}%'
        cur=conn.execute('''SELECT original_url,short_code,visit_count,created_at FROM url 
                         WHERE original_url LIKE ? OR short_code LIKE ?
                         ORDER by id DESC''', (search_term, search_term))
        return cur.fetchall()
    
def delete_url_by_code(short_code):
    with sqlite3.connect(DB_NAME) as conn:
        conn.execute('''DELETE FROM url WHERE short_code=?''',(short_code,))
        conn.commit()

def get_analytics():
    with sqlite3.connect(DB_NAME) as conn:
        cur=conn.execute('''SELECT COUNT(*) FROM url''')
        total_urls = cur.fetchone()[0]
        
        cur=conn.execute('''SELECT SUM(visit_count) FROM url''')
        total_visits = cur.fetchone()[0] or 0
        
        cur=conn.execute('''SELECT original_url,short_code,visit_count,created_at FROM url 
                         ORDER by visit_count DESC LIMIT 5''')
        top_urls = cur.fetchall()
        
        return {
            'total_urls': total_urls,
            'total_visits': total_visits,
            'top_urls': top_urls
        }

def check_short_code_exists(short_code):
    with sqlite3.connect(DB_NAME) as conn:
        cur=conn.execute('''SELECT id FROM url WHERE short_code=?''',(short_code,))
        return cur.fetchone() is not None
