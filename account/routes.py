from django.db.utils import IntegrityError
from flask import Blueprint, render_template, redirect, url_for, flash, session
from .forms import RegisterForm, LoginForm
from .models import User

bp = Blueprint("account", __name__)

@bp.route("/register", methods=["GET", "POST"])
def register():
    form = RegisterForm()
    if form.validate_on_submit():
        user = User()
        form.populate_obj(user)
