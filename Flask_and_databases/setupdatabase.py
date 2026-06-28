from basic import db,Puppy,app

with app.app_context():
#create all the tables --> transforming modal class to table
    db.create_all()


    sam=Puppy('Sammy',3)
    frank=Puppy('Frankie',4)

    #none,none
    print(sam.id)
    print(frank.id)

    db.session.add_all([sam,frank])

    db.session.commit()


    print(sam.id)
    print(frank.id)


