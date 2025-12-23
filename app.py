from flask import Flask, render_template, request, redirect, url_for

semua_pesan = [] 

app = Flask(__name__)

@app.route("/", methods=['GET', 'POST'])
def home():
    if request.method == 'POST':
        nama = request.form.get('nama')
        pesan = request.form.get('pesan')
        
        if nama and pesan:
            data_baru = {
                'nama': nama,
                'pesan': pesan
            }
            semua_pesan.append(data_baru)
        
        return redirect(url_for('home'))

    return render_template("index.html", semua_pesan=semua_pesan)


@app.route("/agile_page") 
def agile_page():
    return render_template("agile_page.html")

@app.route("/other_page")
def other_page():
    return render_template("other_page.html")

@app.route("/inggris_page")
def inggris_page():
    return render_template("inggris_page.html")

@app.route("/tahfidz_page")
def tahfidz_page():
    return render_template("tahfidz_page.html")

@app.route("/it_page")
def it_page():
    return render_template("it_page.html")


if __name__ == "__main__":
    app.run(debug=True)