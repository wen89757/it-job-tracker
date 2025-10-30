from flask import Flask, render_template, request, jsonify, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
import os
import datetime

app = Flask(__name__)
# SQLite数据库配置（默认）
# app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///jobs.db'

# MySQL数据库配置（已配置用户提供的凭据）
# 格式: mysql://用户名:密码@主机地址:端口号/数据库名?charset=utf8mb4
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:132132132m@localhost:3306/it_jobs?charset=utf8mb4'

app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# 定义岗位模型
class Job(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    company_name = db.Column(db.String(100), nullable=False)
    position_name = db.Column(db.String(100), nullable=False)
    salary = db.Column(db.String(50), nullable=False)
    requirements = db.Column(db.Text, nullable=False)
    location = db.Column(db.String(100))
    posted_date = db.Column(db.DateTime, default=datetime.datetime.utcnow)
    status = db.Column(db.String(20), default='未投递')  # 未投递、已投递、面试中、已录用、已拒绝

# 确保数据库初始化
with app.app_context():
    db.create_all()

@app.route('/')
def index():
    # 获取筛选参数
    company_filter = request.args.get('company', '')
    position_filter = request.args.get('position', '')
    status_filter = request.args.get('status', '')
    
    # 构建查询
    query = Job.query
    
    if company_filter:
        query = query.filter(Job.company_name.contains(company_filter))
    if position_filter:
        query = query.filter(Job.position_name.contains(position_filter))
    if status_filter and status_filter != '全部':
        query = query.filter(Job.status == status_filter)
    
    jobs = query.order_by(Job.posted_date.desc()).all()
    
    # 获取所有状态选项
    status_options = ['全部', '未投递', '已投递', '面试中', '已录用', '已拒绝']
    
    return render_template('index.html', jobs=jobs, company_filter=company_filter, 
                          position_filter=position_filter, status_filter=status_filter,
                          status_options=status_options)

@app.route('/add_job', methods=['POST'])
def add_job():
    if request.method == 'POST':
        company_name = request.form['company_name']
        position_name = request.form['position_name']
        salary = request.form['salary']
        requirements = request.form['requirements']
        location = request.form['location']
        status = request.form.get('status', '未投递')
        
        new_job = Job(
            company_name=company_name,
            position_name=position_name,
            salary=salary,
            requirements=requirements,
            location=location,
            status=status
        )
        
        try:
            db.session.add(new_job)
            db.session.commit()
            return redirect(url_for('index'))
        except:
            return '添加岗位信息失败'

@app.route('/delete_job/<int:id>')
def delete_job(id):
    job_to_delete = Job.query.get_or_404(id)
    
    try:
        db.session.delete(job_to_delete)
        db.session.commit()
        return redirect(url_for('index'))
    except:
        return '删除岗位信息失败'

@app.route('/edit_job/<int:id>', methods=['GET', 'POST'])
def edit_job(id):
    job = Job.query.get_or_404(id)
    
    if request.method == 'POST':
        job.company_name = request.form['company_name']
        job.position_name = request.form['position_name']
        job.salary = request.form['salary']
        job.requirements = request.form['requirements']
        job.location = request.form['location']
        job.status = request.form['status']
        
        try:
            db.session.commit()
            return redirect(url_for('index'))
        except:
            return '更新岗位信息失败'
    else:
        status_options = ['未投递', '已投递', '面试中', '已录用', '已拒绝']
        return render_template('edit.html', job=job, status_options=status_options)

if __name__ == '__main__':
    app.run(debug=True)