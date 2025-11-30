# app.py

from flask import Flask, render_template, request, redirect, url_for, flash
from db import get_all_users, create_user, update_user, delete_user, get_user_by_id

app = Flask(__name__)
app.secret_key = "rahasia_flask_tugas"  # buat flash message


@app.route("/", methods=["GET"])
def index():
    users = get_all_users()
    edit_id = request.args.get("edit_id")

    user_to_edit = None
    if edit_id:
        try:
            edit_id_int = int(edit_id)
            user_to_edit = get_user_by_id(edit_id_int)
        except ValueError:
            user_to_edit = None

    return render_template("index.html", users=users, user_to_edit=user_to_edit)


@app.route("/save", methods=["POST"])
def save_user():
    """
    Menangani Create & Update dari form yang sama.
    Kalau field id kosong -> create
    Kalau terisi -> update
    """
    user_id = request.form.get("id", "").strip()
    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip()
    secret_note = request.form.get("secret_note", "").strip()
    action = request.form.get("action")

    if not name or not email or not secret_note:
        flash("Nama, email, dan catatan rahasia wajib diisi.", "error")
        return redirect(url_for("index"))

    # Create baru
    if action == "create" or user_id == "":
        ok = create_user(name, email, secret_note)
        if ok:
            flash("User berhasil ditambahkan (terenkripsi).", "success")
        else:
            flash("Gagal menambahkan user. Cek koneksi database.", "error")
        return redirect(url_for("index"))

    # Update existing
    try:
        user_id_int = int(user_id)
    except ValueError:
        flash("ID tidak valid untuk update.", "error")
        return redirect(url_for("index"))

    ok = update_user(user_id_int, name, email, secret_note)
    if ok:
        flash(f"User dengan ID {user_id_int} berhasil diupdate.", "success")
    else:
        flash(f"Gagal update user dengan ID {user_id_int}.", "error")

    return redirect(url_for("index"))


@app.route("/delete/<int:user_id>", methods=["POST"])
def delete(user_id):
    ok = delete_user(user_id)
    if ok:
        flash(f"User dengan ID {user_id} berhasil dihapus.", "success")
    else:
        flash(f"Gagal menghapus user dengan ID {user_id}.", "error")
    return redirect(url_for("index"))


if __name__ == "__main__":
    # Jalankan server Flask
    app.run(debug=True)
