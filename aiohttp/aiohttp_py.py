from aiohttp import web 
import sqlite3




def init_db():
    conn = sqlite3.connect('aiohttp_py.db')
    cur = conn.cursor()
    cur.execute('''CREATE TABLE IF NOT EXISTS user( id INTEGER PRIMARY KEY AUTOINCREMENT,
                                                    username TEXT UNIQUE,
                                                    password TEXT 
                )
                ''')
    
    conn.commit()
    conn.close()

#handler of signin
async def register(request):
    print('register called')
    data = await request.json()
    print('data recived',data)
    username = data.get('username')
    password = data.get('password')
    conn = sqlite3.connect('aiohttp_py.db')
    try:
        conn.execute('''INSERT INTO user(username,password) VALUES (?,?)''',(username,password))
        conn.commit()
        return web.json_response({'status' : 'ok'})
    except sqlite3.IntegrityError:
        return web.json_response({'status' : 'User already exists'},status=409)
    finally:
        conn.close()


#handler of loggin
async def login(request):
    data = await request.json()
    username = data.get('username')
    password = data.get('password')
    conn = sqlite3.connect('aiohttp_py.db')
    cur = conn.cursor()
    cur.execute('SELECT * FROM user WHERE username = ? AND password = ? ',(username,password))
    user = cur.fetchall
    conn.close()
    if user:
        return web.json_response('status:logged in')
    
    return web.json_response('error:Invalidcredentials',status=401)


app = web.Application()
app.add_routes([
    web.post('/register',register),
    web.post('/login',login)
])

if __name__ == '__main__':
    init_db()                        
    web.run_app(app,port=8080)