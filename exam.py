from flask import Flask,redirect,render_template,url_for,request,jsonify,session,flash,abort
from flask_mysqldb import MySQL
from datetime import date
from flask_session import Session
from otp import genotp
from sdmail import sendmail
from tokenreset import token
# from itsdangerous import TimedJSONWebSignatureSerializer as Serializer

app=Flask(__name__)
app.secret_key='#kingu'
app.config['MYSQL_HOST'] ='localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD']='admin'
app.config['MYSQL_DB']='onlineexam'
app.config["SESSION_TYPE"] = "filesystem"
mysql=MySQL(app)
@app.route('/')
def home():
    return render_template('index.html')
@app.route('/viewstudent')
def studentinfo():
    return render_template('studentclick.html')
@app.route('/viewadmin')
def admininfo():
    return render_template('adminclick.html')
@app.route('/studentsignin',methods=['GET','POST'])
def studentsignin():
    if request.method=='POST':
        firstname=request.form['firstname']
        lastname=request.form['lastname']
        mobilenumber=request.form['mobile']
        email=request.form['email']
        stid=request.form['studentid']
        username=request.form['username']
        password=request.form['password']
        cursor=mysql.connection.cursor() 
        otp=genotp()
        subject='Thanks for registering'
        body = 'your one time password is- '+otp
        sendmail(email,subject,body)
        return render_template('otp.html',otp=otp,studentid=stid,firstname=firstname,lastname=lastname,mobilenumber=mobilenumber,emailaddress=email,username=username,password=password)
        cursor=mysql.connection.cursor()
        cursor.execute('insert into student(firstname,lastname,contactnumber,emailaddress,studentid,username,password) values(%s,%s,%s,%s,%s,%s,%s)',[firstname,lastname,mobilenumber,emailaddress,studentid,username,password])
        mysql.connection.commit()
        cursor.close()
        return redirect(url_for('studentlogin'))
        cursor.execute('select count(*) from student where username=%s',[username])
        count=cursor.fetchone()[0]
        cursor.execute('select count(*) from student where emailaddress=%s',[email])
        count1=cursor.fetchone()[0]
        cursor.close()
        if count==1:
            flash('username already in use')
            return render_template('studentsignin.html')
        elif count1==1:
            flash('Email already in use')
            return render_template('studentsignin.html')
        data={'lname':lname,'fname':fname,'phno':phno,'stid':stid,'username':username,'password':password,'email':email}
        subject='Email Confirmation'
        body=f"Thanks for signing up\n\nfollow this link for further steps-{url_for('confirm',token=token(data,salt),_external=True)}"
        sendmail(to=email,subject=subject,body=body)
        flash('Confirmation link sent to mail')
        return redirect(url_for('login'))
        return render_template('registration.html')
    return render_template('studentsignin.html')


@app.route('/studentlogin', methods=['GET', 'POST'])
def studentlogin():
    if request.method == 'POST':
    
        student_id = request.form.get('studentid', '').strip()
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '').strip()

    
        if not student_id or not username or not password:
            flash('All fields are required')
            return redirect(url_for('studentlogin'))

        try:
            cursor = mysql.connection.cursor()
            query = "SELECT password FROM student WHERE studentid=%s AND username=%s"
            cursor.execute(query, (student_id, username))
            result = cursor.fetchone() 

        except Exception as e:
            print(e)
            flash('Database connection error')
            return redirect(url_for('studentlogin'))

        else:
            cursor.close() 

            if result:
                stored_password = result[0]
                if stored_password == password:
                    
                    session['studentid'] = student_id
                    session['user'] = username
                    flash('Login successful')

                
                    cursor = mysql.connection.cursor()
                    cursor.execute("SELECT * FROM payments WHERE studentid=%s", [student_id])
                    payment = cursor.fetchone()
                    cursor.close()

                    if payment:
                        return redirect(url_for('studentdashboard'))
                    else:
                        return redirect(url_for('payment'))
                else:
                    flash('Incorrect password. Try again.')
                    return redirect(url_for('studentlogin'))
            else:
                flash('Student ID or username is incorrect. Please check your details.')
                return redirect(url_for('studentlogin'))

    
    return render_template('studentlogin.html')


@app.route('/confirm/<token>')
def confirm(token):
    try:
        serializer=URLSafeTimedSerializer(secret_key)
        data=serializer.loads(token,salt=salt,max_age=180)
    except Exception as e:
        #print(e)
        return 'Link Expired register again'
    else:
        cursor=mydb.cursor(buffered=True)
        username=data['username']
        cursor.execute('select count(*) from users where username=%s',[username])
        count=cursor.fetchone()[0]
        if count==1:
            cursor.close()
            flash('You are already registerterd!')
            return redirect(url_for('login'))
        else:
            cursor.execute('insert into users values(%s,%s,%s)',[data['username'],data['password'],data['email']])
            mydb.commit()
            cursor.close()
            flash('Details registered!')
            return redirect(url_for('login'))
    

@app.route('/otp/<otp>/<studentid>/<firstname>/<lastname>/<mobilenumber>/<emailaddress>/<username>/<password>',methods=['POST','GET'])
def getotp(otp,studentid,firstname,lastname,emailaddress,mobilenumber,username,password):
    if request.method == 'POST':
        OTP=request.form['otp']
        if otp == OTP:
            cursor=mysql.connection.cursor() 
            cursor.execute('insert into student(firstname,lastname,contactnumber,emailaddress,studentid,username,password) values(%s,%s,%s,%s,%s,%s,%s)',[firstname,lastname,mobilenumber,emailaddress,studentid,username,password])
            mysql.connection.commit()
            cursor.close()
            flash('Details registered successfully')
            return redirect(url_for('studentlogin'))
        else:
            flash('wrong OTP')

    return render_template('otp.html',otp=otp,studentid=studentid,firstname=firstname,lastname=lastname,mobilenumber=mobilenumber,emailaddress=emailaddress,username=username,password=password)


@app.route('/forgotpassword',methods=('GET', 'POST'))
def forgotpassword():
    if request.method=='POST':
        studentid = request.form['id']
        cursor=mysql.connection.cursor() 
        cursor.execute('select studentid from student') 
        deta=cursor.fetchall() 
        print(deta)
        if (int(studentid),) in deta:
            cursor.execute('select emailaddress from student where studentid=%s',[studentid])
            data=cursor.fetchone()[0]
            cursor.close()
            subject=f'Reset Password for {data}'
            body=f'Reset the passwword using-\{request.host+url_for("resetpwd",token=token(studentid,300))}'
            sendmail(data,subject,body)
            flash('Reset link sent to your registered mail id')
            return redirect(url_for('studentlogin'))
        else:
            flash('user does not exits')
    return render_template('forgot.html')

@app.route('/resetpwd/<token>',methods=('GET', 'POST'))
def resetpwd(token):
    try:
        s=Serializer(app.config['SECRET_KEY'])
        id1=s.loads(token)['user']
        if request.method=='POST':
            npwd = request.form['npassword']
            cpwd = request.form['cpassword']
            if npwd == cpwd:
                cursor=mysql.connection.cursor()
                cursor.execute('update student set password=%s where studentid=%s',[npwd,id1])
                mysql.connection.commit()
                cursor.close()
                return 'Password reset Successfull'
            else:
                return 'Password does not matched try again'
        return render_template('newpassword.html')
    except Exception as e:
        abort(410,description='reset link expired')

@app.route('/adminsignin',methods=['GET','POST'])
def adminsignin():
    cursor=mysql.connection.cursor()
    cursor.execute('SELECT count(*) from admin')
    result=int(cursor.fetchone()[0])
    cursor.close()
    if result>0:
        return render_template('noadmin.html')
    else:
        if request.method=='POST':
            firstname=request.form['firstname']
            lastname=request.form['lastname']
            mobilenumber=request.form['mobile']
            emailaddress=request.form['email']
            username=request.form['username']
            password=request.form['password']
            cursor=mysql.connection.cursor()
            cursor.execute('insert into admin(firstname,lastname,mobilenumber,emailaddress,username,password) values(%s,%s,%s,%s,%s,%s)',[firstname,lastname,mobilenumber,emailaddress,username,password])
            mysql.connection.commit()
            cursor.close()
            return redirect(url_for('adminlogin'))
    return render_template('adminsignin.html')


@app.route('/studentbase')
def studentbase():
    user=session['user']
    return render_template('studentbase.html')


@app.route('/studentvalidate', methods=['POST'])
def studentvalidate():
    user = request.form.get('user', '').strip()
    password = request.form.get('password', '').strip()
    students = request.form.get('studentid', '').strip()

    if not user or not password or not students:
        flash('All fields are required')
        return redirect(url_for('studentlogin'))

    cursor = mysql.connection.cursor()
    cursor.execute('SELECT studentid, username, password FROM student WHERE studentid=%s', [students])
    data = cursor.fetchone()
    cursor.close()

    if data is None:
        flash('Student ID not found. Please check your details.')
        return redirect(url_for('studentlogin'))

    studentid_db, username_db, password_db = data

    if user == username_db and password == password_db:
        session['user'] = username_db
        session['studentid'] = studentid_db


        cursor = mysql.connection.cursor()
        cursor.execute("SELECT * FROM payments WHERE studentid=%s", [studentid_db])
        payment = cursor.fetchone()
        cursor.close()

        if payment:
            return redirect(url_for('studentdashboard'))
        else:
            return redirect(url_for('payment'))
    else:
        flash('Username or password is incorrect. Try again.')
        return redirect(url_for('studentlogin'))



@app.route('/checkpayment')
def checkpayment():
    studentid = session['studentid']

    cursor = mysql.connection.cursor()
    cursor.execute("SELECT * FROM payments WHERE studentid=%s",[studentid])
    data = cursor.fetchone()
    cursor.close()

    if data:
        return redirect(url_for('studentdashboard'))
    else:
        return redirect(url_for('payment'))


@app.route('/studentdashboard')
def studentdashboard():
    if 'studentid' not in session:
        return redirect(url_for('studentlogin'))

    studentid = session['studentid']

    
    cursor = mysql.connection.cursor()
    cursor.execute("SELECT * FROM payments WHERE studentid=%s", [studentid])
    payment = cursor.fetchone()
    cursor.close()

    if not payment:
        
        flash("Please complete the payment first.")
        return redirect(url_for('payment'))

    
    cursor = mysql.connection.cursor()
    cursor.execute('SELECT count(*) FROM courses')
    total_courses = cursor.fetchone()[0]
    cursor.close()

    return render_template('studentdashboard.html', data=total_courses)


@app.route('/coursedetails')
def studentcoursedetails():
    cursor=mysql.connection.cursor()
    cursor.execute('SELECT * from courses')
    courselist=cursor.fetchall()    
    cursor.close()
    return render_template('studentcoursedetails.html',courselist=courselist)
@app.route('/studentexam')
def studentexam():
    cursor=mysql.connection.cursor()   
    cursor.execute('SELECT course_name from courses')
    data=cursor.fetchall()
    #data1=data[0]
    #print(data)
    #print(a)
    cursor.close()
    return render_template('studentexam.html',coursename=data)
@app.route('/examinstructions/<coursename>')
def takeexam(coursename):
    return render_template('takeexam.html',coursename=coursename)
@app.route('/attempts/<coursename>')
def attempt(coursename):
    students=session['studentid']
    cursor=mysql.connection.cursor()
    cursor.execute('select course_id from courses where course_name=%s',[coursename])
    course_id=cursor.fetchone()[0]
    cursor.execute('select count(*) from submit where studentid=%s and course_id=%s',[students,course_id])
    result=int(cursor.fetchone()[0])
    if result>0:
        return render_template('noattempt.html')
    else:
        return redirect(url_for('takeexam',coursename=coursename))
@app.route('/submission')
def submit():
    return render_template('examsubmit.html')


@app.route('/startexam/<coursename>', methods=['GET','POST'])
def startexam(coursename):

    cursor = mysql.connection.cursor()

    # get course id
    cursor.execute('SELECT course_id FROM courses WHERE course_name=%s',[coursename])
    course_id = cursor.fetchone()[0]

    # get questions
    cursor.execute('SELECT question_id,question,course_id,option1,option2,option3,option4,marks FROM questions WHERE course_id=%s',[course_id])
    data = cursor.fetchall()

    cursor.close()

    if request.method == 'POST':

        studentid = session['studentid']

        cursor = mysql.connection.cursor()

        for q in data:

            question_id = q[0]

            selected_option = request.form.get(f"q{question_id}")

            cursor.execute(
                'INSERT INTO submit(optionselected,studentid,course_id,question_id) VALUES(%s,%s,%s,%s)',
                (selected_option, studentid, course_id, question_id)
            )

        mysql.connection.commit()
        cursor.close()

        return redirect(url_for('submit'))

    return render_template('startexam.html', data=data, course_id=course_id)




@app.route('/studentmarks')
def studentmarks():
    students=session['studentid']
    #print(students)
    cursor=mysql.connection.cursor()
    cursor.execute('select distinct(course_id) from submit where studentid=%s',[students]);
    courseid=cursor.fetchall()
    #print(courseid)
    cursor.close()
    return render_template('studentmarks.html',courseid=courseid)    
@app.route('/checkmarks/<courseid>',methods=['GET'])
def checkmarks(courseid):
    students=session['studentid']
    #print(students)
    cursor=mysql.connection.cursor()
    cursor.execute('select distinct(question_id) from submit where course_id=%s',[courseid])
    question_id=cursor.fetchall()
    cursor.execute('select count(question_id) from questions where course_id=%s',[courseid])
    data=cursor.fetchone()[0]
    cursor.execute('select sum(marks) from questions where course_id=%s',[courseid])
    data1=cursor.fetchone()[0]
    #print(question_id)
    cursor.execute('select optionselected from submit where studentid=%s and course_id=%s',[students,courseid])
    selectedoption=cursor.fetchall()
    #print(selectedoption)
    cursor.execute('select correctoption  from questions where course_id=%s',[courseid])
    correctoption=cursor.fetchall()
    print(correctoption)
    cursor.execute('select marks from questions where course_id=%s',[courseid])
    marks=cursor.fetchall()
    #print(correctoption)    
    for i in question_id:        
        count=0
        for l,m,n in zip(correctoption,selectedoption,marks):
            if l==m:
                count+=int(n[0])
            else:
                count+=0            
    cursor.close()
    return render_template('checkmarks.html',count=count,courseid=courseid,data=data,data1=data1)
@app.route('/adminlogin')
def adminlogin():
    return render_template('adminlogin.html')
@app.route('/adminbase')
def adminbase():
    return render_template('adminbase.html')
@app.route('/adminvalidate',methods=['POST'])
def adminvalidate():
    user=request.form['username']
    password=request.form['password']
    cursor=mysql.connection.cursor()
    cursor.execute('SELECT username,PASSWORD from admin ')
    data=cursor.fetchall()[0]
    userid=data[0]
    admin_password=data[1]
    cursor.close()
    if user==userid and password==admin_password:
        return redirect(url_for('adminbase'))
    else:
        return redirect(url_for('adminsignin'))


@app.route('/admindashboard')
def admindashboard():
    cursor=mysql.connection.cursor()
    cursor.execute('SELECT count(*) from student')
    data=cursor.fetchall()
    a=data[0]
    total_registered=a[0]
    cursor.execute('SELECT count(*) from courses')
    data1=cursor.fetchall()
    a=data1[0]
    total_courses=a[0]
    cursor.execute('SELECT count(*) from questions')
    data2=cursor.fetchall()
    a=data2[0]
    total_questions=a[0]
    cursor.close()
    return render_template('admindashboard.html',total_registered=total_registered,total_courses=total_courses,total_questions=total_questions)
@app.route('/adminstudent')
def adminstudent():
    cursor=mysql.connection.cursor()
    cursor.execute('SELECT count(*) from student')
    data=cursor.fetchall()
    a=data[0]
    total_registered=a[0]
    cursor.close()
    return render_template('adminstudent.html',total_registered=total_registered)
@app.route('/admincourse')
def admincourse():    
    return render_template('admincourse.html')
@app.route('/adminquestion')
def adminquestion():
    return render_template('adminquestion.html')
@app.route('/adminviewstudent')
def adminviewstudent():
    cursor=mysql.connection.cursor()
    cursor.execute('SELECT * from student')
    studentlist=cursor.fetchall()
    cursor.close()
    return render_template('adminviewstudent.html',studentlist=studentlist)
@app.route('/adminviewcourse')
def adminviewcourse():
    cursor=mysql.connection.cursor()
    cursor.execute('SELECT * from courses')
    courselist=cursor.fetchall()    
    cursor.close()
    return render_template('adminviewcourse.html',courselist=courselist)
@app.route('/adminviewquestion')
def adminviewquestion():
    cursor=mysql.connection.cursor()
    cursor.execute('SELECT course_id,question from questions')
    questionslist=cursor.fetchall()
    cursor.close()
    return render_template('adminviewquestion.html',questionslist=questionslist)
@app.route('/adminaddcourse',methods=['GET','POST'])
def adminaddcourse():
    if request.method=='POST':
        courseid=request.form['courseid']
        coursename=request.form['coursename']
        duration=request.form['courseduration']
        cursor=mysql.connection.cursor()
        cursor.execute('insert into courses(course_id,course_name,duration) values(%s,%s,%s)',[courseid,coursename,duration])
        mysql.connection.commit()
        cursor.close()
        return redirect(url_for('adminviewcourse'))
    return render_template('adminaddcourse.html')
@app.route('/adminaddquestion',methods=['GET','POST'])
def adminaddquestion():
    cursor=mysql.connection.cursor()
    cursor.execute('select course_id from courses')
    data=cursor.fetchall()
    cursor.close()
    if request.method=='POST':
        courseid=request.form['courseid']
        questionid=request.form['questionid']
        question=request.form['question']
        marks=request.form['marks']
        option1=request.form['option1']
        option2=request.form['option2']
        option3=request.form['option3']
        option4=request.form['option4']
        correctanswer=request.form['correctanswer']
        cursor=mysql.connection.cursor()
        cursor.execute('insert into questions(question_id,question,course_id,option1,option2,option3,option4,correctoption,marks) values(%s,%s,%s,%s,%s,%s,%s,%s,%s)',[questionid,question,courseid,option1,option2,option3,option4,correctanswer,marks])
        mysql.connection.commit()
        return redirect(url_for('adminquestion'))       
    return render_template('adminaddquestion.html',data=data)

@app.route('/logout')
def logout():
    session.clear()  
    return redirect(url_for('home'))

# @app.route('/payment', methods=['GET','POST'])
# def payment():
#     if 'studentid' not in session:
#         return redirect(url_for('studentlogin'))

#     studentid = session['studentid']

    
#     cursor = mysql.connection.cursor()
#     cursor.execute("SELECT * FROM payments WHERE studentid=%s", [studentid])
#     payment_data = cursor.fetchone()
#     cursor.close()

#     if payment_data:
        
#         flash("You have already completed the payment.")
#         return redirect(url_for('studentdashboard'))

#     if request.method == 'POST':
#         amount = request.form['amount']
#         today = date.today()

#         cursor = mysql.connection.cursor()
#         cursor.execute(
#             "INSERT INTO payments(studentid,amount,payment_date) VALUES(%s,%s,%s)",
#             (studentid, amount, today)
#         )
#         mysql.connection.commit()
#         cursor.close()

#         flash("Payment successful!")
#         return redirect(url_for('studentdashboard'))

#     return render_template('payment.html')

@app.route('/payment', methods=['GET','POST'])
def payment():

    if 'studentid' not in session:
        return redirect(url_for('studentlogin'))

    studentid = session['studentid']

    if request.method == 'POST':

        amount = request.form['amount']
        today = date.today()

        cursor = mysql.connection.cursor()
        cursor.execute(
            "INSERT INTO payments(studentid,amount,payment_date) VALUES(%s,%s,%s)",
            (studentid, amount, today)
        )
        mysql.connection.commit()
        cursor.close()

        flash("Payment successful!")

        return redirect(url_for('studentdashboard'))

    return render_template('payment.html')


@app.route('/paymenthistory')
def paymenthistory():

    studentid = session['studentid']

    cursor = mysql.connection.cursor()
    cursor.execute("SELECT * FROM payments WHERE studentid=%s",[studentid])
    data = cursor.fetchall()
    cursor.close()
    if 'studentid' not in session:
        return redirect(url_for('studentlogin'))

    return render_template('paymenthistory.html',data=data)





 

 
app.run(debug=True)
