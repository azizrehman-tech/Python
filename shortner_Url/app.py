from flask import Flask,request,redirect,render_template,jsonify,Response,send_file
import random
import string
import io
import csv
import qrcode
from urllib.parse import urlparse
from model import(
    init_db,
    insert_url,
    get_url,
    increment_url,
    get_all_url,
    delete_url_by_code,
    get_analytics,
    check_short_code_exists,
    delete_multiple_urls,
    search_urls
)
app=Flask(__name__)
init_db()

def generate_short_code(length=6):
    return ''.join(random.choices(string.ascii_letters+string.digits,k=length))

def is_valid_url(url):
    try:
        result = urlparse(url)
        return all([result.scheme, result.netloc])
    except:
        return False

@app.route("/",methods=['POST','GET'])
def index():
    if request.method =="POST":
        original_url=request.form.get('url','').strip()
        custom_code=request.form.get('custom_code','').strip()
        
        if not original_url:
            return render_template('index.html',all_url=get_all_url(),error='URL is required!')
        
        if not is_valid_url(original_url):
            if not original_url.startswith(('http://', 'https://')):
                original_url = 'https://' + original_url
        
        if custom_code:
            if len(custom_code) < 3:
                return render_template('index.html',all_url=get_all_url(),error='Custom code must be at least 3 characters!')
            if check_short_code_exists(custom_code):
                return render_template('index.html',all_url=get_all_url(),error='This short code already exists!')
            short_code = custom_code
        else:
            short_code=generate_short_code()
        
        insert_url(original_url,short_code)
        return redirect("/")
    all_url=get_all_url()
    return render_template('index.html',all_url=all_url)

@app.route("/analytics")
def analytics():
    data = get_analytics()
    return render_template('analytics.html',analytics=data)

@app.route("/api/copy/<short_code>")
def api_copy(short_code):
    return jsonify({'short_link': f'localhost:8000/{short_code}'})

@app.route("/api/qr/<short_code>")
def api_qr(short_code):
    """Generate QR code for a short URL"""
    url = f'http://localhost:8000/{short_code}'
    qr = qrcode.QRCode(version=1, box_size=10, border=4)
    qr.add_data(url)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")
    
    img_buffer = io.BytesIO()
    img.save(img_buffer, format='PNG')
    img_buffer.seek(0)
    
    return send_file(img_buffer, mimetype='image/png')

@app.route("/api/export")
def api_export():
    """Export all URLs to CSV"""
    all_urls = get_all_url()
    
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(['Original URL', 'Short Code', 'Short Link', 'Visits', 'Created At'])
    
    for url in all_urls:
        writer.writerow([url[0], url[1], f'http://localhost:8000/{url[1]}', url[2], url[3]])
    
    output.seek(0)
    return Response(
        output.getvalue(),
        mimetype='text/csv',
        headers={'Content-Disposition': 'attachment; filename=urls_export.csv'}
    )

@app.route("/api/bulk-delete", methods=['POST'])
def api_bulk_delete():
    """Delete multiple URLs at once"""
    data = request.get_json()
    short_codes = data.get('short_codes', [])
    if short_codes:
        delete_multiple_urls(short_codes)
    return jsonify({'success': True, 'deleted': len(short_codes)})

@app.route("/api/search")
def api_search():
    """Search URLs by query"""
    query = request.args.get('q', '')
    if query:
        results = search_urls(query)
    else:
        results = get_all_url()
    return jsonify([{
        'original_url': r[0],
        'short_code': r[1],
        'visit_count': r[2],
        'created_at': r[3]
    } for r in results])

@app.route("/about")
def about():
    return "This is amazing course on pyhton...."

@app.route('/<short_code>')
def redirect_url(short_code):
    url_data=get_url(short_code)
    if url_data:
        increment_url(short_code)
        return redirect(url_data[1])
    return render_template('404.html')

@app.route('/delete/<short_code>',methods=['POST'])
def delete_url(short_code):
    delete_url_by_code(short_code)
    return redirect("/")

if __name__ =="__main__":
    app.run(debug=True,host='0.0.0.0',port=8000)