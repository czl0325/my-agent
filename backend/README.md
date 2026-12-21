`pytest -v -s` -s：输出print的信息。 -v：调试模式

* 查看路由
`flask --app app.http.app routes`
* 生成迁移文件
`flask --app app.http.app db init`
`flask --app app.http.app db migrate -m '创建app表'`
`flask --app app.http.app db upgrade`