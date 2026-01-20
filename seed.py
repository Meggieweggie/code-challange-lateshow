from app import app, db, Episode, Guest, Appearance
import csv

def seed_data():
    with app.app_context():
        db.drop_all()
        db.create_all()
        
        episodes = {}
        guests = {}
        
        with open('seed_data.csv', 'r') as file:
            reader = csv.DictReader(file)
            for row in reader:
                if row['date'] and row['number']:
                    episode_num = int(row['number'])
                    if episode_num not in episodes:
                        episode = Episode(date=row['date'], number=episode_num)
                        db.session.add(episode)
                        episodes[episode_num] = episode
                
                if row['guest_name'] and row['occupation']:
                    guest_name = row['guest_name']
                    if guest_name not in guests:
                        guest = Guest(name=guest_name, occupation=row['occupation'])
                        db.session.add(guest)
                        guests[guest_name] = guest
        
        db.session.commit()
        
        with open('seed_data.csv', 'r') as file:
            reader = csv.DictReader(file)
            for row in reader:
                if row['rating'] and row['guest_name']:
                    episode_num = int(row['number'])
                    episode = episodes[episode_num]
                    guest = guests[row['guest_name']]
                    
                    appearance = Appearance(
                        rating=int(row['rating']),
                        episode_id=episode.id,
                        guest_id=guest.id
                    )
                    db.session.add(appearance)
        
        db.session.commit()
        print("Database seeded successfully!")

if __name__ == '__main__':
    seed_data()