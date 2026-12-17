from flask_wtf import FlaskForm
from wtforms.validators import DataRequired, Length
from wtforms import StringField

class CompletionReq(FlaskForm):
    query = StringField(
        "Query",
        validators=[
            DataRequired(message="缺少必要参数"),
            Length(max=2000, message="query 最多支持 2000 个字符"),
        ],
    )