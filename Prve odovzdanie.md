# 1. Opis projektu, čo je cieľom.

The goal of the project is to create a search engine over a database of movies. The primary data will be collected from a TMDB (The Movie Database) website. The collected data will then be enriched with additional information from Wikipedia. The final system will allow users to search for movies and people and retrieve relevant information about them.

The database will contain information about movies such as their title, description, release year, ratings, genres, countries, languages, and release dates. It will also contain information about people involved in filmmaking, including their name, description and photo.

# 2. Odkaz na stránky, ktoré ste scrapovali + aké dáta ste extrahovali (5 ukážok).

I have collected the list of 10 000 movie IDs form: https://www.themoviedb.org/movie/ by visiting the page with browser emulator and scrolling down until it is not possible anymore

Then I visited following pages for every movie ID:

1. https://www.themoviedb.org/movie/`ID`?language=en-US - from witch I extracted most information about the movie

2. https://www.themoviedb.org/movie/`ID`/cast?language=en-US - from witch I extracted the information about the whole move cast and crew

Examples of the data extracted:

```csv
id,title,year,genres,duration_in_minutes,rating,num_of_ratings,description,status,language,budget_usd,revenue_usd,top_crew,top_cast,all_crew,all_cast
969681,Spider-Man: Brand New Day,2026,"['Science Fiction', 'Action', 'Adventure']",145,85,5408,Fighting crime full-time as Spider-Man in a world that doesn't remember him—and the pressure of seeing his old friends move on without him—sparks a change in Peter Parker he may not have the power to control. But that transformation might also be the only thing that can stop a shocking new threat to the city and those he loves - a powerful villain no one can even see.,Released,English,"225,000,000","2,512,865,567","[{'name': 'Steve Ditko', 'id': '7625', 'role': 'Characters'}, {'name': 'Stan Lee', 'id': '7624', 'role': 'Characters'}, {'name': 'Destin Daniel Cretton', 'id': '1144604', 'role': 'Director'}, {'name': 'Erik Sommers', 'id': '1350918', 'role': 'Writer'}, {'name': 'Chris McKenna', 'id': '1246890', 'role': 'Writer'}]","[{'name': 'Tom Holland', 'id': '1136406', 'role': 'Peter Parker / Spider-Man'}, {'name': 'Sadie Sink', 'id': '1590797', 'role': 'Jean Grey'}, {'name': 'Tramell Tillman', 'id': '2028037', 'role': ""William 'Bill' Metzger""}, {'name': 'Zendaya', 'id': '505710', 'role': 'MJ'}, {'name': 'Jacob Batalon', 'id': '1649152', 'role': 'Ned Leeds'}, {'name': 'Jon Bernthal', 'id': '19498', 'role': 'Frank Castle / Punisher'}, {'name': 'Mark Ruffalo', 'id': '103', 'role': 'Bruce Banner / Hulk'}, {'name': 'Florence Pugh', 'id': '1373737', 'role': 'Yelena Belova / Black Widow'}, {'name': 'Liza Colón-Zayas', 'id': '59693', 'role': 'Detective Jean DeWolff'}]","[{'name': 'Alex Smith', 'id': '2833913', 'role': 'Art Direction'}, {'name': 'Diego De Lajonquiere', 'id': '2107263', 'role': 'Art Direction'}, {'name': 'Julian Ashby', 'id': '9818', 'role': 'Art Direction'}, {'name': 'Luke Whitelock', 'id': '2014406', 'role': 'Art Direction'}, {'name': 'Mike Stallion', 'id': '983309', 'role': 'Art Direction'}, {'name': 'Oliver Carroll', 'id': '1574034', 'role': 'Art Direction'}, {'name': 'Charles Wood', 'id': '32349', 'role': 'Production Design'}, {'name': 'Ty Teiger', 'id': '1334496', 'role': 'Property Master'}, {'name': 'John Bush', 'id': '66552', 'role': 'Set Decoration'}, {'name': 'Katie Ralph', 'id': '4391253', 'role': 'Set Decoration'}, {'name': 'Robert Consing', 'id': '1463304', 'role': 'Storyboard Artist'}, {'name': 'Soren Bendt Aaboe Pedersen', 'id': '2420350', 'role': 'Storyboard Artist'}, {'name': 'Todd Harris', 'id': '1457950', 'role': 'Storyboard Artist'}, {'name': 'Tracey Wilson', 'id': '2143600', 'role': 'Storyboard Artist'}, {'name': 'Thomas Brown', 'id': '1326451', 'role': 'Supervising Art Director'}, {'name': 'Simon Finney', 'id': '1430188', 'role': '""B"" Camera Operator'}, {'name': 'Peter Hayley-Barker', 'id': '3448760', 'role': 'Best Boy Grip'}, {'name': 'Caleb Craig', 'id': '6372712', 'role': 'Camera Trainee'}, {'name': 'Jay Patel', 'id': '3595573', 'role': 'Digital Imaging Technician'}, {'name': 'Brett Pawlak', 'id': '1194884', 'role': 'Director of Photography'}, {'name': 'Arron Monkman', 'id': '2495035', 'role': 'First Assistant ""A"" Camera'}, {'name': 'Jacob Barrie', 'id': '2010733', 'role': 'First Assistant ""B"" Camera'}, {'name': 'Steve Ellingworth', 'id': '1829852', 'role': 'Key Grip'}, {'name': 'Evelina Zliobaite', 'id': '3200630', 'role': 'Other'}, {'name': 'Grace Clinton', 'id': '5846613', 'role': 'Other'}, {'name': 'Lisa Trinder', 'id': '6372751', 'role': 'Other'}, {'name': 'Tommy Shackles', 'id': '3689906', 'role': 'Other'}, {'name': 'Kristi Gilligan', 'id': '4176959', 'role': 'Second Assistant ""A"" Camera'}, {'name': 'Luke Lloyd', 'id': '3658185', 'role': 'Second Assistant ""B"" Camera'}, {'name': 'John Gamble', 'id': '1388894', 'role': 'Second Unit Director of Photography'}, {'name': 'Lucy Bowring', 'id': '1798508', 'role': 'Assistant Costume Designer'}, {'name': 'Rebecca Ioannou', 'id': '6400885', 'role': 'Costume Coordinator'}, {'name': 'Sanja Milkovic Hays', 'id': '2519', 'role': 'Costume Design'}, {'name': 'Andrew Hunt', 'id': '1439747', 'role': 'Costume Supervisor'}, {'name': 'Anthony Drewett', 'id': '1772293', 'role': 'Costumer'}, {'name': 'Kate Abraham', 'id': '1460748', 'role': 'Costumer'}, {'name': 'Ryo Murakawa', 'id': '1781647', 'role': 'Hair Supervisor'}, {'name': 'Heba Thorisdottir', 'id': '1389609', 'role': 'Makeup Artist'}, {'name': 'Alessandro Bertolazzi', 'id': '1318874', 'role': 'Hair Designer, Makeup Designer'}, {'name': 'Liz Ann Bowden', 'id': '2082445', 'role': 'Makeup Supervisor'}, {'name': 'Eve Levasseur-Marineau', 'id': '5580397', 'role': 'CG Supervisor'}, {'name': 'James Carson', 'id': '4095795', 'role': 'CG Supervisor'}, {'name': 'Klaus Frederiksen', 'id': '6378357', 'role': 'CG Supervisor'}, {'name': 'Mark Pascoe', 'id': '2341641', 'role': 'CG Supervisor'}, {'name': 'Ryan Avery Finch Cushman', 'id': '6378321', 'role': 'CG Supervisor'}, {'name': 'Nathan Kim', 'id': '2611616', 'role': 'Choreographer'}, {'name': 'Mat Thompson', 'id': '2092316', 'role': 'Digital Producer'}, {'name': 'Lee Briggs', 'id': '1998244', 'role': 'Executive Visual Effects Producer'}, {'name': 'Xiang-Yang Xu', 'id': '5740906', 'role': 'Fight Choreographer'}, {'name': 'Lucas Blake', 'id': '6353519', 'role': 'Loader'}, {'name': 'Ben Essex', 'id': '2243619', 'role': 'Other'}, {'name': 'Christopher Clark Cowan', 'id': '3419064', 'role': 'Other'}, {'name': 'Fabien Gorchon', 'id': '5967569', 'role': 'Other'}, {'name': 'Fletcher Williams', 'id': '5478602', 'role': 'Post Production Assistant'}, {'name': 'Teresa Juarez', 'id': '6372732', 'role': 'Post Production Assistant'}, {'name': 'Andrew K. Ross', 'id': '3803060', 'role': 'Post Production Supervisor'}, {'name': 'Andy Hennigan', 'id': '4533722', 'role': 'Production Controller'}, {'name': 'Jason Bogard', 'id': '1718278', 'role': 'Production Controller'}, {'name': 'Jack English', 'id': '6540563', 'role': 'Security'}, {'name': 'Flavia Kropf', 'id': '6324533', 'role': 'Set Production Assistant'}, {'name': 'Leonard Woodcock', 'id': '2773127', 'role': 'Stunt Coordinator'}, {'name': 'Marlow Warrington-Mattei', 'id': '2151822', 'role': 'Stunt Coordinator'}, {'name': 'Peng Zhang', 'id': '1331704', 'role': 'Stunt Coordinator'}, {'name': 'Anthony Correa Baniaga Jr.', 'id': '5510739', 'role': 'Stunt Double'}, {'name': 'Fan Xiaoshuang', 'id': '3745346', 'role': 'Stunt Double'}, {'name': 'Jade Lye', 'id': '4115448', 'role': 'Stunt Double'}, {'name': 'Luke Scott', 'id': '1278128', 'role': 'Stunt Double'}, {'name': 'Maureen Lavoyer', 'id': '3352337', 'role': 'Stunt Double'}, {'name': 'Rick English', 'id': '1870653', 'role': 'Stunt Double'}, {'name': 'Adam Lord', 'id': '6386411', 'role': 'Stunts'}, {'name': 'Adam Smith', 'id': '2431700', 'role': 'Stunts'}, {'name': 'Aidan Kennedy', 'id': '5507127', 'role': 'Stunts'}, {'name': 'Andy Butcher', 'id': '1778221', 'role': 'Stunts'}, {'name': 'Boris Martinez', 'id': '1275797', 'role': 'Stunts'}, {'name': 'Christopher Tomkins', 'id': '5666269', 'role': 'Stunts'}, {'name': 'Dan Lucking', 'id': '6386412', 'role': 'Stunts'}, {'name': 'Daniel Adams', 'id': '2630050', 'role': 'Stunts'}, {'name': 'Dave Ramsay', 'id': '6386420', 'role': 'Stunts'}, {'name': 'Dylan Woodcock', 'id': '6386430', 'role': 'Stunts'}, {'name': 'Elise Lamb', 'id': '2604099', 'role': 'Stunts'}, {'name': 'Elliot Murray', 'id': '3304543', 'role': 'Stunts'}, {'name': 'Fraser Malik', 'id': '6386413', 'role': 'Stunts'}, {'name': 'Gary Hoptrough', 'id': '1561302', 'role': 'Stunts'}, {'name': 'George Smith', 'id': '4931140', 'role': 'Stunts'}, {'name': 'George Surry', 'id': '4182223', 'role': 'Stunts'}, {'name': 'Izaiah Aduhene', 'id': '4517396', 'role': 'Stunts'}, {'name': 'James Nestor', 'id': '4985824', 'role': 'Stunts'}, {'name': 'James Pogson', 'id': '6386416', 'role': 'Stunts'}, {'name': 'Jaydon Paddock', 'id': '6386414', 'role': 'Stunts'}, {'name': 'Joel Conlan', 'id': '1753309', 'role': 'Stunts'}, {'name': 'Kian Lloyd', 'id': '4931141', 'role': 'Stunts'}, {'name': 'Kirk Zammit', 'id': '6386433', 'role': 'Stunts'}, {'name': 'Leo Woodruff', 'id': '1868623', 'role': 'Stunts'}, {'name': 'Lewis Young', 'id': '2752012', 'role': 'Stunts'}, {'name': 'Longji Chen', 'id': '6386401', 'role': 'Stunts'}, {'name': 'Mark Higgins', 'id': '4144636', 'role': 'Stunts'}, {'name': 'Martin Ivanov', 'id': '1704313', 'role': 'Stunts'}, {'name': 'Matthew Bell', 'id': '2846579', 'role': 'Stunts'}, {'name': 'Mauro Calo', 'id': '2910276', 'role': 'Stunts'}, {'name': 'Michael Denton', 'id': '4122892', 'role': 'Stunts'}, {'name': 'Michael Phillips', 'id': '6386415', 'role': 'Stunts'}, {'name': 'Mickey Rutter', 'id': '6386423', 'role': 'Stunts'}, {'name': 'Nathan Kennedy', 'id': '6386410', 'role': 'Stunts'}, {'name': 'Nicholas Daines', 'id': '2038955', 'role': 'Stunts'}, {'name': 'Nick Roeten', 'id': '1263800', 'role': 'Stunts'}, {'name': 'Nina Armstrong', 'id': '1032068', 'role': 'Stunts'}, {'name': 'Robert Davidson', 'id': '6386406', 'role': 'Stunts'}, {'name': 'Ruben Maldonado', 'id': '1315612', 'role': 'Stunts'}, {'name': 'Saeb Abul Ragheb', 'id': '2143787', 'role': 'Stunts'}, {'name': 'Shane Steyn', 'id': '1074618', 'role': 'Stunts'}, {'name': 'Steven Whitley', 'id': '3528046', 'role': 'Stunts'}, {'name': 'Tim Rodger', 'id': '6386421', 'role': 'Stunts'}, {'name': 'Tom Buckley', 'id': '4786182', 'role': 'Stunts'}, {'name': 'Venice Smith', 'id': '2527069', 'role': 'Stunts'}, {'name': 'Vitas Le Bas', 'id': '4453406', 'role': 'Stunts'}, {'name': 'Weifei Jin', 'id': '6386408', 'role': 'Stunts'}, {'name': 'Will Breslin', 'id': '6386392', 'role': 'Stunts'}, {'name': 'Zhuang Zhuang Wang', 'id': '6386427', 'role': 'Stunts'}, {'name': 'Alex Saviuk', 'id': '5211491', 'role': 'Thanks'}, {'name': 'Bill Everett', 'id': '1770815', 'role': 'Thanks'}, {'name': 'Bill Mantlo', 'id': '1768857', 'role': 'Thanks'}, {'name': 'Bob Gale', 'id': '1058', 'role': 'Thanks'}, {'name': 'Bob Wiacek', 'id': '6380062', 'role': 'Thanks'}, {'name': 'Brian Michael Bendis', 'id': '1382000', 'role': 'Thanks'}, {'name': 'Chip Zdarsky', 'id': '4251225', 'role': 'Thanks'}, {'name': 'Chris Claremont', 'id': '934847', 'role': 'Thanks'}, {'name': 'Dale Keown', 'id': '3668083', 'role': 'Thanks'}, {'name': 'Dan Slott', 'id': '2647893', 'role': 'Thanks'}, {'name': 'Devin Grayson', 'id': '3154693', 'role': 'Thanks'}, {'name': 'Don Heck', 'id': '18877', 'role': 'Thanks'}, {'name': 'Dwayne McDuffie', 'id': '105644', 'role': 'Thanks'}, {'name': 'Erik Larsen', 'id': '1249201', 'role': 'Thanks'}, {'name': 'Ernie Colon', 'id': '3580759', 'role': 'Thanks'}, {'name': 'Frank Miller', 'id': '2293', 'role': 'Thanks'}, {'name': 'Gerry Conway', 'id': '35287', 'role': 'Thanks'}, {'name': 'Humberto Ramos', 'id': '3599280', 'role': 'Thanks'}, {'name': 'J. Michael Straczynski', 'id': '33045', 'role': 'Thanks'}, {'name': 'J.G. Jones', 'id': '3154698', 'role': 'Thanks'}, {'name': 'Jack Kirby', 'id': '18866', 'role': 'Thanks'}, {'name': 'Jim Lee', 'id': '207202', 'role': 'Thanks'}, {'name': 'Jimmy Palmiotti', 'id': '127466', 'role': 'Thanks'}, {'name': 'Joe Casey', 'id': '1237905', 'role': 'Thanks'}, {'name': 'Joe Kelly', 'id': '207269', 'role': 'Thanks'}, {'name': 'Joe Quesada', 'id': '1187909', 'role': 'Thanks'}, {'name': 'John Byrne', 'id': '1194953', 'role': 'Thanks'}, {'name': 'John Romita Sr.', 'id': '1195199', 'role': 'Thanks'}, {'name': 'Klaus Janson', 'id': '1370762', 'role': 'Thanks'}, {'name': 'Leinil Francis Yu', 'id': '3315367', 'role': 'Thanks'}, {'name': 'Lloyd Lee Choi', 'id': '1706318', 'role': 'Thanks'}, {'name': 'Marc Guggenheim', 'id': '171830', 'role': 'Thanks'}, {'name': 'Marco Checchetto', 'id': '5283828', 'role': 'Thanks'}, {'name': 'Mark Bagley', 'id': '2476524', 'role': 'Thanks'}, {'name': 'Mark Millar', 'id': '87172', 'role': 'Thanks'}, {'name': 'Mike Deodato', 'id': '3202362', 'role': 'Thanks'}, {'name': 'Mike Wieringo', 'id': '3371070', 'role': 'Thanks'}, {'name': 'Pat Lee', 'id': '6380053', 'role': 'Thanks'}, {'name': 'Pepe Larraz', 'id': '6380044', 'role': 'Thanks'}, {'name': 'Peter David', 'id': '156223', 'role': 'Thanks'}, {'name': 'Phillip Kennedy Johnson', 'id': '6380036', 'role': 'Thanks'}, {'name': 'Reginald Hudlin', 'id': '68215', 'role': 'Thanks'}, {'name': 'Ross Andru', 'id': '3483265', 'role': 'Thanks'}, {'name': 'Sal Buscema', 'id': '1238004', 'role': 'Thanks'}, {'name': 'Sara Pichelli', 'id': '3672686', 'role': 'Thanks'}, {'name': 'Stephen Segovia', 'id': '6380056', 'role': 'Thanks'}, {'name': 'Steve Gerber', 'id': '34933', 'role': 'Thanks'}, {'name': 'Steve McNiven', 'id': '3539229', 'role': 'Thanks'}, {'name': 'Steve Rude', 'id': '2339153', 'role': 'Thanks'}, {'name': 'Terry Dodson', 'id': '3539218', 'role': 'Thanks'}, {'name': 'Todd McFarlane', 'id': '64849', 'role': 'Thanks'}, {'name': 'Zeb Wells', 'id': '1219669', 'role': 'Thanks'}, {'name': 'Jeremy Mamisao', 'id': '6378338', 'role': 'Visual Effects Editor'}, {'name': 'Jeff Okabayashi', 'id': '1740449', 'role': 'First Assistant Director'}, {'name': 'Jo Beckett', 'id': '1404875', 'role': 'Script Supervisor'}, {'name': 'Sallie Hard', 'id': '2469813', 'role': 'Second Assistant Director'}, {'name': 'Peng Zhang', 'id': '1331704', 'role': 'Second Unit Director'}, {'name': 'Frazer Fennell-Ball', 'id': '2151796', 'role': 'Second Unit First Assistant Director'}, {'name': 'Aaron Gordon', 'id': '4509185', 'role': 'Third Assistant Director'}, {'name': 'Tom Poole', 'id': '2052490', 'role': 'Colorist'}, {'name': 'Gina Sansom', 'id': '1618327', 'role': 'Editor'}, {'name': 'Harry Yoon', 'id': '1383143', 'role': 'Editor'}, {'name': 'Nat Sanders', 'id': '148737', 'role': 'Editor'}, {'name': 'Ana Forte', 'id': '3243558', 'role': 'Editorial Production Assistant'}, {'name': 'Irene Chun', 'id': '2924828', 'role': 'First Assistant Editor'}, {'name': 'Kevin Hickman', 'id': '1408401', 'role': 'First Assistant Editor'}, {'name': 'Leslie Webb', 'id': '1536977', 'role': 'First Assistant Editor'}, {'name': 'Robert Malina', 'id': '1018071', 'role': 'First Assistant Editor'}, {'name': 'Jolie McCauley', 'id': '5653956', 'role': 'Other'}, {'name': 'Kristin Derella', 'id': '2480439', 'role': 'Other'}, {'name': 'Tiago Barros', 'id': '4420862', 'role': 'Other'}, {'name': 'Karl Goff', 'id': '6372720', 'role': 'Electrician'}, {'name': 'Jonathan Spencer', 'id': '1411137', 'role': 'Chief Lighting Technician, Gaffer'}, {'name': 'Anton Sanders', 'id': '6372725', 'role': 'Other'}, {'name': 'Sam Bull', 'id': '2988183', 'role': 'Standby Rigger'}, {'name': 'Sarah Halley Finn', 'id': '7232', 'role': 'Casting'}, {'name': 'Hillary Maloney', 'id': '6092450', 'role': 'Casting Assistant'}, {'name': 'Molly Doyle', 'id': '1653682', 'role': 'Casting Associate'}, {'name': 'Emily Fong', 'id': '3462666', 'role': 'Co-Producer'}, {'name': 'Mitchell Bell', 'id': '1117747', 'role': 'Co-Producer'}, {'name': 'Louis D&#39;Esposito', 'id': '57027', 'role': 'Executive Producer'}, {'name': 'Lillie Jeffrey', 'id': '1546743', 'role': 'Location Casting'}, {'name': 'Reg Poerscout-Edgerton', 'id': '1018073', 'role': 'Location Casting'}, {'name': 'George Goodliffe', 'id': '5921070', 'role': 'Payroll Accountant'}, {'name': 'McKenzie Mosley', 'id': '5478599', 'role': 'Post Production Coordinator'}, {'name': 'Amy Pascal', 'id': '1425616', 'role': 'Producer'}, {'name': 'Avi Arad', 'id': '7626', 'role': 'Producer'}, {'name': 'Kevin Feige', 'id': '10850', 'role': 'Producer'}, {'name': 'Rachel O&#39;Connor', 'id': '1774412', 'role': 'Producer'}, {'name': 'Miguel Pariente', 'id': '3593641', 'role': 'Production Accountant'}, {'name': 'Danielle Stanners', 'id': '3693862', 'role': 'Production Supervisor'}, {'name': 'David Cain', 'id': '1553295', 'role': 'Executive Producer, Unit Production Manager'}, {'name': 'Katie Byles', 'id': '3167141', 'role': 'Unit Production Manager'}, {'name': 'Sarah Bourgeois', 'id': '1667947', 'role': 'Assistant Sound Editor'}, {'name': 'Cliff Masterson', 'id': '5814988', 'role': 'Conductor'}, {'name': 'Cameron Steenhagen', 'id': '1424160', 'role': 'Dialogue Editor'}, {'name': 'Julie Diaz', 'id': '2993842', 'role': 'Dialogue Editor'}, {'name': 'Adam DeCoster', 'id': '1412456', 'role': 'Foley Artist'}, {'name': 'Gary A. Hecker', 'id': '1077782', 'role': 'Foley Artist'}, {'name': 'Mike Horton', 'id': '1444916', 'role': 'Foley Artist'}, {'name': 'Travis Crotts', 'id': '2099167', 'role': 'Foley Editor'}, {'name': 'Jeff Gross', 'id': '2133974', 'role': 'Foley Mixer'}, {'name': 'Clayton Weber', 'id': '1392603', 'role': 'Foley Supervisor'}, {'name': 'Sanjeeta Khullar', 'id': '6400903', 'role': 'Music Coordinator'}, {'name': 'Alex Levy', 'id': '1519432', 'role': 'Music Editor'}, {'name': 'Paul Apelgren', 'id': '1389136', 'role': 'Music Editor'}, {'name': 'Dave Jordan', 'id': '24192', 'role': 'Music Supervisor'}, {'name': 'Justine von Winterfeldt', 'id': '2753113', 'role': 'Music Supervisor'}, {'name': 'Jeff Kryka', 'id': '1463822', 'role': 'Orchestrator'}, {'name': 'Michael Giacchino', 'id': '15347', 'role': 'Original Music Composer'}, {'name': 'Michael Ling', 'id': '5378255', 'role': 'Other'}, {'name': 'John Casali', 'id': '1685991', 'role': 'Production Sound Mixer'}, {'name': 'Bad Bunny', 'id': '2550161', 'role': 'Songs'}, {'name': 'Chuck Michael', 'id': '113075', 'role': 'Sound Designer'}, {'name': 'Luke Gibleon', 'id': '1099633', 'role': 'Sound Designer'}, {'name': 'Jeff Sawyer', 'id': '1417516', 'role': 'Sound Effects Editor'}, {'name': 'Jessie Pariseau', 'id': '1435643', 'role': 'Sound Effects Editor'}, {'name': 'Greg P. Russell', 'id': '42034', 'role': 'Sound Re-Recording Mixer'}, {'name': 'Onnalee Blank', 'id': '931976', 'role': 'Sound Re-Recording Mixer'}, {'name': 'Jack Whittaker', 'id': '1408799', 'role': 'Sound Designer, Supervising Sound Editor'}, {'name': 'Katy Wood', 'id': '1458578', 'role': 'Supervising Sound Editor'}, {'name': 'Kiel Figgins', 'id': '2116589', 'role': 'Animation Supervisor'}, {'name': 'Richard Smith', 'id': '1473421', 'role': 'Animation Supervisor'}, {'name': 'Amanda Pamela Llewellyn', 'id': '5814821', 'role': 'Compositing Lead'}, {'name': 'Cynthia Rodriguez del Castillo', 'id': '1646537', 'role': 'Compositing Lead'}, {'name': 'Eric Andrusyszyn', 'id': '2285844', 'role': 'Compositing Lead'}, {'name': 'Gayanath Dayasundara', 'id': '2893880', 'role': 'Compositing Lead'}, {'name': 'Naoki Otsuki', 'id': '1731419', 'role': 'Compositing Lead'}, {'name': 'Riley Gray', 'id': '3772797', 'role': 'Compositing Lead'}, {'name': 'Ankitsingh Rathor', 'id': '2163297', 'role': 'Compositing Supervisor'}, {'name': 'Jeremie Ducrocq', 'id': '2150866', 'role': 'Compositing Supervisor'}, {'name': 'Jeremie Lodomez', 'id': '2701290', 'role': 'Compositing Supervisor'}, {'name': 'Kelvin Richie Ha Yee', 'id': '5814820', 'role': 'Compositing Supervisor'}, {'name': 'Ruochen Wang', 'id': '2698736', 'role': 'Compositing Supervisor'}, {'name': 'Sule Bryan', 'id': '6378358', 'role': 'Compositing Supervisor'}, {'name': 'Zac Campbell', 'id': '2137708', 'role': 'Compositing Supervisor'}, {'name': 'Emily Faw', 'id': '3816495', 'role': 'Imaging Science'}, {'name': 'John Quartel', 'id': '1721872', 'role': 'Imaging Science'}, {'name': 'Alistair Williams', 'id': '2441460', 'role': 'Special Effects Supervisor'}, {'name': 'Anik Seguin', 'id': '1401147', 'role': 'VFX Editor'}, {'name': 'Jennifer Pearson', 'id': '103536', 'role': 'VFX Editor'}, {'name': 'Kosta Saric', 'id': '1408326', 'role': 'VFX Editor'}, {'name': 'Michael Fendick', 'id': '4983754', 'role': 'VFX Editor'}, {'name': 'Robert Drwila', 'id': '1703134', 'role': 'VFX Editor'}, {'name': 'Tyler Whitman', 'id': '3803061', 'role': 'VFX Editor'}, {'name': 'Ryan Meinerding', 'id': '1935207', 'role': 'Visual Development'}, {'name': 'Adele McCann', 'id': '5520909', 'role': 'Visual Effects Coordinator'}, {'name': 'Aegean Cordell', 'id': '6378344', 'role': 'Visual Effects Coordinator'}, {'name': 'Camila Demarchi', 'id': '4096049', 'role': 'Visual Effects Coordinator'}, {'name': 'Carolyn Newes', 'id': '3322775', 'role': 'Visual Effects Coordinator'}, {'name': 'Cole Cartwright', 'id': '6378341', 'role': 'Visual Effects Coordinator'}, {'name': 'Colette Emery-Chevalier', 'id': '6378345', 'role': 'Visual Effects Coordinator'}, {'name': 'Doriana Farrell', 'id': '6378322', 'role': 'Visual Effects Coordinator'}, {'name': 'Gabriela Aguilar Mora', 'id': '6378323', 'role': 'Visual Effects Coordinator'}, {'name': 'Jason Ethier', 'id': '6378347', 'role': 'Visual Effects Coordinator'}, {'name': 'Jayna Waldman', 'id': '5613629', 'role': 'Visual Effects Coordinator'}, {'name': 'Kathleen Baldakin', 'id': '6378324', 'role': 'Visual Effects Coordinator'}, {'name': 'Kiran Manna', 'id': '6378351', 'role': 'Visual Effects Coordinator'}, {'name': 'Leslie Ann Tuazon', 'id': '6378352', 'role': 'Visual Effects Coordinator'}, {'name': 'Marcela Coto', 'id': '6372740', 'role': 'Visual Effects Coordinator'}, {'name': 'Mengjie Joey Shen', 'id': '6378325', 'role': 'Visual Effects Coordinator'}, {'name': 'Nitesh Kotian', 'id': '6378348', 'role': 'Visual Effects Coordinator'}, {'name': 'Rachel Holiday', 'id': '6372743', 'role': 'Visual Effects Coordinator'}, {'name': 'Sam Hnatiuk', 'id': '6378326', 'role': 'Visual Effects Coordinator'}, {'name': 'Sam MacDougall', 'id': '6372741', 'role': 'Visual Effects Coordinator'}, {'name': 'Sami Chakhachiro', 'id': '6378342', 'role': 'Visual Effects Coordinator'}, {'name': 'Sophie Dafesh', 'id': '4617883', 'role': 'Visual Effects Coordinator'}, {'name': 'Victoria Best', 'id': '6378327', 'role': 'Visual Effects Coordinator'}, {'name': 'Vincent Lesperance', 'id': '3469732', 'role': 'Visual Effects Coordinator'}, {'name': 'Austin Aplin', 'id': '1638562', 'role': 'Visual Effects Producer'}, {'name': 'Christopher Elke', 'id': '1389668', 'role': 'Visual Effects Producer'}, {'name': 'David Masure-Bosco', 'id': '1930171', 'role': 'Visual Effects Producer'}, {'name': 'James Turner', 'id': '5227940', 'role': 'Visual Effects Producer'}, {'name': 'Perdita Carvil', 'id': '6127153', 'role': 'Visual Effects Producer'}, {'name': 'Andrea Itzel Cortes Montemayor', 'id': '6378329', 'role': 'Visual Effects Production Assistant'}, {'name': 'Anna K. Fischer', 'id': '5478624', 'role': 'Visual Effects Production Assistant'}, {'name': 'Annette Fan-Zhu', 'id': '6378353', 'role': 'Visual Effects Production Assistant'}, {'name': 'Claudia Kim', 'id': '6372745', 'role': 'Visual Effects Production Assistant'}, {'name': 'Jamie Alexander Scott', 'id': '6378355', 'role': 'Visual Effects Production Assistant'}, {'name': 'Andrea Hathazi', 'id': '2096894', 'role': 'Visual Effects Production Manager'}, {'name': 'Sarah Stauffer', 'id': '2776257', 'role': 'Visual Effects Production Manager'}, {'name': 'William Newirth', 'id': '4178468', 'role': 'Visual Effects Production Manager'}, {'name': 'Chris Waegner', 'id': '1928587', 'role': 'Visual Effects Supervisor'}, {'name': 'Jerome Chen', 'id': '42261', 'role': 'Visual Effects Supervisor'}, {'name': 'Mark Bakowski', 'id': '1551913', 'role': 'Visual Effects Supervisor'}, {'name': 'Richard Baker', 'id': '6084297', 'role': 'Visual Effects Supervisor'}, {'name': 'Robert Allman', 'id': '2701286', 'role': 'Visual Effects Supervisor'}, {'name': 'Robert Winter', 'id': '1728552', 'role': 'Visual Effects Supervisor'}, {'name': 'Steve Ditko', 'id': '7625', 'role': 'Characters, Comic Book'}, {'name': 'Justin Kuritzkes', 'id': '1658190', 'role': 'Other'}, {'name': 'Chris McKenna', 'id': '1246890', 'role': 'Writer'}, {'name': 'Erik Sommers', 'id': '1350918', 'role': 'Writer'}]",
1423191,Resident Evil,2026,"['Horror', 'Science Fiction', 'Adventure']",95,73,928,"Medical courier Bryan unwittingly finds himself fighting for survival as one fateful, horrifying night collapses around him in chaos.",Released,English,"75,000,000","320,225,000","[{'name': 'Zach Cregger', 'id': '84833', 'role': 'Director, Writer'}, {'name': 'Shay Hatten', 'id': '2104243', 'role': 'Writer'}]","[{'name': 'Austin Abrams', 'id': '148992', 'role': 'Bryan'}, {'name': 'Paul Walter Hauser', 'id': '1294982', 'role': 'Paul'}, {'name': 'Kali Reis', 'id': '3119545', 'role': 'Maxine'}, {'name': 'Zach Cherry', 'id': '1838225', 'role': 'Carl'}, {'name': 'Johnno Wilson', 'id': '1169291', 'role': 'Officer Wilson'}, {'name': 'Shaun W. Loeser', 'id': '2445714', 'role': 'Puker'}, {'name': 'Zach Cregger', 'id': '84833', 'role': 'Intercom (voice)'}, {'name': 'Emily Piggford', 'id': '1362996', 'role': 'Dr. Maria Stokes'}, {'name': 'Will Merrick', 'id': '1221073', 'role': 'Dave'}]","[{'name': 'Dan Sucharipa', 'id': '3425539', 'role': 'Art Direction'}, {'name': 'Tom Hammock', 'id': '1098783', 'role': 'Production Design'}, {'name': 'Nora Sopková', 'id': '2384712', 'role': 'Set Decoration'}, {'name': 'Martina Ter-Akopowá', 'id': '1334494', 'role': 'Supervising Art Director'}, {'name': 'Dariusz Wolski', 'id': '120', 'role': 'Director of Photography'}, {'name': 'Lada Bímová', 'id': '2484479', 'role': 'Hairstylist, Makeup Artist'}, {'name': 'Vera Boyadzhieva', 'id': '2723152', 'role': 'Key Hair Stylist, Key Makeup Artist'}, {'name': 'Klára Capková', 'id': '4189552', 'role': 'Hairstylist, Makeup Artist'}, {'name': 'Deb Watson', 'id': '132589', 'role': 'Hair Designer, Makeup Designer'}, {'name': 'Blanka Vávrová', 'id': '4065381', 'role': 'Special Effects Makeup Artist'}, {'name': 'Jakub Zombí Gründler', 'id': '1806531', 'role': 'Special Effects Makeup Artist'}, {'name': 'Mariia Ortynska', 'id': '5896048', 'role': 'Special Effects Makeup Artist'}, {'name': 'Anna Lipoldová', 'id': '4871013', 'role': 'Stunts'}, {'name': 'Chris Antsiou', 'id': '6508683', 'role': 'Stunts'}, {'name': 'David Bílek', 'id': '4762053', 'role': 'Stunts'}, {'name': 'David Průša', 'id': '4590616', 'role': 'Stunts'}, {'name': 'Frantisek Deak', 'id': '1297391', 'role': 'Stunts'}, {'name': 'Ivo Zubaty', 'id': '2296205', 'role': 'Stunts'}, {'name': 'Jakub Fiřt', 'id': '4813145', 'role': 'Stunts'}, {'name': 'Jan Astl', 'id': '3547626', 'role': 'Stunts'}, {'name': 'Jan Carlo Petrina', 'id': '6508719', 'role': 'Stunts'}, {'name': 'Jindřich Klaus', 'id': '1692291', 'role': 'Stunts'}, {'name': 'Kamil Sghaier', 'id': '6506570', 'role': 'Stunts'}, {'name': 'Klára Palivcová', 'id': '2525919', 'role': 'Stunts'}, {'name': 'Linda Bílková', 'id': '6508698', 'role': 'Stunts'}, {'name': 'Magdalena Šittová', 'id': '2832950', 'role': 'Stunts'}, {'name': 'Marek Brichcin', 'id': '2296202', 'role': 'Stunts'}, {'name': 'Marek Svitek', 'id': '1411038', 'role': 'Stunts'}, {'name': 'Martin Spur', 'id': '2899669', 'role': 'Stunts'}, {'name': 'Shaun W. Loeser', 'id': '2445714', 'role': 'Stunts'}, {'name': 'Zuzana Drdacka', 'id': '1691597', 'role': 'Stunts'}, {'name': 'Sean Guest', 'id': '53530', 'role': 'First Assistant Director'}, {'name': 'Petr Matousek', 'id': '6489167', 'role': 'Second Assistant Director'}, {'name': 'Allison Jones', 'id': '41080', 'role': 'Casting'}, {'name': 'Oliver Berben', 'id': '674', 'role': 'Executive Producer'}, {'name': 'Richard S. Wright', 'id': '3954', 'role': 'Executive Producer'}, {'name': 'Robert Bernacchi', 'id': '3959', 'role': 'Executive Producer'}, {'name': 'Asad Qizilbash', 'id': '2457600', 'role': 'Producer'}, {'name': 'Carter Swan', 'id': '1058615', 'role': 'Producer'}, {'name': 'Miri Yoon', 'id': '1123422', 'role': 'Producer'}, {'name': 'Robert Kulzer', 'id': '4017', 'role': 'Producer'}, {'name': 'Roy Lee', 'id': '21036', 'role': 'Producer'}, {'name': 'Victor Hadida', 'id': '31516', 'role': 'Executive Producer, Producer'}, {'name': 'Zach Cregger', 'id': '84833', 'role': 'Producer'}, {'name': 'Ludek Vomacka', 'id': '1721340', 'role': 'Unit Production Manager'}, {'name': 'Ryan Holladay', 'id': '2379292', 'role': 'Original Music Composer'}, {'name': 'Viktor Prášil', 'id': '1360848', 'role': 'Production Sound Mixer'}, {'name': 'Erin Oakley', 'id': '1400071', 'role': 'Supervising Sound Editor'}, {'name': 'Alex Berson', 'id': '1855834', 'role': 'Compositing Supervisor'}, {'name': 'Nathan Abbot', 'id': '1559163', 'role': 'Compositing Supervisor'}, {'name': 'Brice R. Parker', 'id': '373986', 'role': 'Visual Effects Producer'}, {'name': 'Janet Walters', 'id': '6213509', 'role': 'Visual Effects Producer'}, {'name': 'Carolyn Shea', 'id': '2504586', 'role': 'Visual Effects Production Manager'}, {'name': 'Alessandro Ongaro', 'id': '1691952', 'role': 'Visual Effects Supervisor'}, {'name': 'Kevin Andrew Smith', 'id': '1457329', 'role': 'Visual Effects Supervisor'}, {'name': 'Zach Cregger', 'id': '84833', 'role': 'Writer'}]",
1291595,Insidious: Out of the Further,2026,"['Horror', 'Thriller']",106,77,718,"Gemma, a young mother raising her daughter in the house she grew up in, discovers she can travel into The Further, the purgatorial realm of lost souls at the heart of the Insidious universe. When something evil comes after her, Gemma discovers an ability that changes everything: she doesn't just enter The Further, she can bring what lives there back to the real world. Once the demons realize her power, our world becomes their playground.",Released,English,"18,000,000","170,272,409","[{'name': 'Jacob Chase', 'id': '131873', 'role': 'Director, Screenplay, Story'}, {'name': 'Leigh Whannell', 'id': '2128', 'role': 'Characters'}, {'name': 'David Leslie Johnson-McGoldrick', 'id': '142686', 'role': 'Story'}]","[{'name': 'Amelia Eve', 'id': '2769222', 'role': 'Gemma Hall'}, {'name': 'Island Austin', 'id': '5426738', 'role': 'Maya Hall'}, {'name': 'Brandon Perea', 'id': '1602972', 'role': 'Nick Mendoza'}, {'name': 'Lin Shaye', 'id': '7401', 'role': 'Elise Rainier'}, {'name': 'Maisie Richardson-Sellers', 'id': '1399526', 'role': 'Clare'}, {'name': 'Sam Spruell', 'id': '55585', 'role': 'Cyrus Lam'}, {'name': 'Joseph Lopez', 'id': '2143439', 'role': 'Lester'}, {'name': 'Robina Beard', 'id': '1547432', 'role': 'Edna'}, {'name': 'Susan Gray', 'id': '1507371', 'role': 'Patsy'}]","[{'name': 'Emily Garretto', 'id': '3869026', 'role': 'Art Department Coordinator'}, {'name': 'Adrian Dalton', 'id': '2647148', 'role': 'Art Direction'}, {'name': 'Josh Carstensen', 'id': '5495801', 'role': 'Assistant Art Director'}, {'name': 'Peter Sidell', 'id': '2360834', 'role': 'Assistant Art Director'}, {'name': 'Sam Jamieson', 'id': '1872427', 'role': 'Assistant Set Decoration'}, {'name': 'Gabrielle Reiher', 'id': '6017175', 'role': 'Assistant Set Dresser'}, {'name': 'Jose Vides', 'id': '4905934', 'role': 'Concept Artist'}, {'name': 'Kevin Cassidy', 'id': '6017172', 'role': 'Concept Artist'}, {'name': 'Joseph Potter', 'id': '1574287', 'role': 'Leadman'}, {'name': 'Nick Bassett', 'id': '132585', 'role': 'Production Design'}, {'name': 'Atoosa Monazami', 'id': '3441340', 'role': 'Set Designer'}, {'name': 'Joseph Gaines', 'id': '2766058', 'role': 'Set Dresser'}, {'name': 'Dylan Shearsby', 'id': '5957998', 'role': 'Storyboard Artist'}, {'name': 'Kate Saunders', 'id': '5495792', 'role': 'Supervising Art Director'}, {'name': 'Dave Garbett', 'id': '1396749', 'role': 'Director of Photography'}, {'name': 'Josh Hanson', 'id': '2364334', 'role': 'Dolly Grip'}, {'name': 'Jason Morling', 'id': '5241641', 'role': 'First Assistant ""A"" Camera'}, {'name': 'Chris Hansford', 'id': '1635041', 'role': 'Grip'}, {'name': 'Sam Newman', 'id': '3523412', 'role': 'Second Assistant ""A"" Camera'}, {'name': 'Aleisha Whitson', 'id': '5496382', 'role': 'Assistant Costume Designer'}, {'name': 'Liz Keogh', 'id': '27750', 'role': 'Costume Design'}, {'name': 'Madeleine Overett', 'id': '2033417', 'role': 'Costume Standby'}, {'name': 'Nicole Lacsni', 'id': '5844202', 'role': 'Costume Standby'}, {'name': 'Rachel Walton', 'id': '3521740', 'role': 'Makeup & Hair'}, {'name': 'Chiara Tripodi', 'id': '1425359', 'role': 'Hair Designer, Makeup Designer'}, {'name': 'Adam Johansen', 'id': '2173173', 'role': 'Prosthetic Designer, Prosthetic Supervisor'}, {'name': 'Lauren Sellwood', 'id': '5576310', 'role': 'Animal Coordinator'}, {'name': 'Catherine Tschaepe', 'id': '5958760', 'role': 'Cast Driver'}, {'name': 'Jenny Kent', 'id': '1402916', 'role': 'Dialect Coach'}, {'name': 'Olivia Petrie', 'id': '6017224', 'role': 'Legal Services'}, {'name': 'Fernando Araujo', 'id': '6496617', 'role': 'Post Production Assistant'}, {'name': 'Daniel Nolan', 'id': '6142575', 'role': 'Special Effects Coordinator'}, {'name': 'Hauk Olafsson', 'id': '1460588', 'role': 'Special Effects Technician'}, {'name': 'Jacob Kyriakidis', 'id': '6017181', 'role': 'Special Effects Technician'}, {'name': 'Robert Plazek', 'id': '1204070', 'role': 'Stand In'}, {'name': 'Mark Rayner', 'id': '1453673', 'role': 'Stunt Coordinator'}, {'name': 'Britt Greeley', 'id': '6017197', 'role': 'Stunt Double'}, {'name': 'Philli Anderson', 'id': '1531200', 'role': 'Stunt Double'}, {'name': 'Elliot Joseph', 'id': '1850294', 'role': 'Stunts'}, {'name': 'Finola Xie', 'id': '3745345', 'role': 'Stunts'}, {'name': 'Hayden Stewart', 'id': '2272451', 'role': 'Stunts'}, {'name': 'Kate Angus', 'id': '3853621', 'role': 'Stunts'}, {'name': 'Matthew Campbell', 'id': '2789464', 'role': 'Stunts'}, {'name': 'Michael M. Foster', 'id': '1635549', 'role': 'Stunts'}, {'name': 'Molly Miller', 'id': '1869246', 'role': 'Stunts'}, {'name': 'Monique Dawes', 'id': '3049093', 'role': 'Stunts'}, {'name': 'Tegan Schiller', 'id': '6017200', 'role': 'Stunts'}, {'name': 'Warwick Sadler', 'id': '1871555', 'role': 'Stunts'}, {'name': 'Mark Wickham', 'id': '1560424', 'role': 'Utility Stunts'}, {'name': 'Maurice Vy', 'id': '6017208', 'role': 'Video Assist Operator'}, {'name': 'Guy Strachan', 'id': '1735825', 'role': 'Script Supervisor'}, {'name': 'Ashford Page', 'id': '3521326', 'role': 'Second Assistant Director'}, {'name': 'Oliver Tummel', 'id': '2622597', 'role': 'Second Assistant Director'}, {'name': 'Mark Rayner', 'id': '1453673', 'role': 'Second Unit Director'}, {'name': 'Matteo Saradini', 'id': '1558723', 'role': 'Digital Intermediate Producer'}, {'name': 'Anna Rottke', 'id': '2848401', 'role': 'Editor'}, {'name': 'Gregory Plotkin', 'id': '995462', 'role': 'Editor'}, {'name': 'Julia Paladino', 'id': '3527302', 'role': 'Assistant Production Coordinator'}, {'name': 'Michelle Ny', 'id': '1632570', 'role': 'Casting Assistant'}, {'name': 'Matthew Nelson', 'id': '2307864', 'role': 'Casting Associate'}, {'name': 'Stevie Ray', 'id': '1973051', 'role': 'Casting Director'}, {'name': 'Adam Folk', 'id': '1015885', 'role': 'Co-Producer'}, {'name': 'Jennifer Scudder Trent', 'id': '2069678', 'role': 'Co-Producer'}, {'name': 'Lilly Tyson', 'id': '2699098', 'role': 'Co-Producer'}, {'name': 'Niccole Ostonio', 'id': '2527392', 'role': 'Executive In Charge Of Post Production'}, {'name': 'Brian Kavanaugh-Jones', 'id': '999763', 'role': 'Executive Producer'}, {'name': 'David Leslie Johnson-McGoldrick', 'id': '142686', 'role': 'Executive Producer'}, {'name': 'Ryan Turek', 'id': '1453475', 'role': 'Executive Producer'}, {'name': 'Steven Schneider', 'id': '995456', 'role': 'Executive Producer'}, {'name': 'Chloe Duckworth', 'id': '6142650', 'role': 'Extras Casting Coordinator'}, {'name': 'Sarah Murphy', 'id': '4767830', 'role': 'Extras Casting Coordinator'}, {'name': 'Julian Bungate', 'id': '3064632', 'role': 'Location Manager'}, {'name': 'Ricky Taing', 'id': '5085413', 'role': 'Payroll Accountant'}, {'name': 'James Wan', 'id': '2127', 'role': 'Producer'}, {'name': 'Jason Blum', 'id': '84348', 'role': 'Producer'}, {'name': 'Leigh Whannell', 'id': '2128', 'role': 'Producer'}, {'name': 'Oren Peli', 'id': '90591', 'role': 'Producer'}, {'name': 'Jack Donaldson', 'id': '5566198', 'role': ""Producer's Assistant""}, {'name': 'Kristin Kruger', 'id': '2248750', 'role': 'Production Accountant'}, {'name': 'Belinda Grixti', 'id': '6017225', 'role': 'Production Coordinator'}, {'name': 'Louisa Bremner', 'id': '6142586', 'role': 'Production Supervisor'}, {'name': 'Nicholas Lyall', 'id': '5576305', 'role': 'Second Assistant Accountant'}, {'name': 'Angelique Badenoch', 'id': '1635488', 'role': 'Unit Production Manager'}, {'name': 'Joseph Bishara', 'id': '73417', 'role': 'Original Music Composer'}, {'name': 'Francis Byrne', 'id': '2184225', 'role': 'Sound Recordist'}, {'name': 'Danny Koerber', 'id': '4313163', 'role': 'Visual Effects Production Manager'}, {'name': 'Timothy Jay Latham', 'id': '4463611', 'role': 'Visual Effects Supervisor'}, {'name': 'David Leslie Johnson-McGoldrick', 'id': '142686', 'role': 'Story'}, {'name': 'Jacob Chase', 'id': '131873', 'role': 'Screenplay, Story'}]",
1368337,The Odyssey,2026,"['Adventure', 'Action', 'Fantasy']",173,80,4125,"Odysseus, the legendary King of Ithaca, embarks on a long and perilous journey home following the Trojan War. Throughout his voyage, he is forced to confront the whims of gods, mythological monsters, and trials that stretch both his cunning and his humanity to the breaking point.",Released,English,"250,000,000","1,779,770,790","[{'name': 'Christopher Nolan', 'id': '525', 'role': 'Director, Writer'}]","[{'name': 'Matt Damon', 'id': '1892', 'role': 'Odysseus'}, {'name': 'Tom Holland', 'id': '1136406', 'role': 'Telemachus'}, {'name': 'Anne Hathaway', 'id': '1813', 'role': 'Penelope'}, {'name': 'Robert Pattinson', 'id': '11288', 'role': 'Antinous'}, {'name': 'Himesh Patel', 'id': '1227717', 'role': 'Eurylochus'}, {'name': 'Charlize Theron', 'id': '6885', 'role': 'Calypso'}, {'name': 'John Leguizamo', 'id': '5723', 'role': 'Eumaeus'}, {'name': 'Travis Scott', 'id': '1978406', 'role': 'Bard'}, {'name': 'Corey Hawkins', 'id': '1154054', 'role': 'Polybus'}]","[{'name': 'Jake Cavallo', 'id': '3634196', 'role': 'Art Direction'}, {'name': 'Luke Whitelock', 'id': '2014406', 'role': 'Art Direction'}, {'name': 'Sam Leake', 'id': '2009105', 'role': 'Art Direction'}, {'name': 'Silvia Stroppa', 'id': '2395160', 'role': 'Art Direction'}, {'name': 'Yunhong Xue', 'id': '6355986', 'role': 'Assistant Art Director'}, {'name': 'Sara Gardner-Gail', 'id': '1852630', 'role': 'Assistant Set Decoration'}, {'name': 'Sara Philpott', 'id': '1378826', 'role': 'Assistant Set Decoration'}, {'name': 'Jill Beecher', 'id': '1673972', 'role': 'Conceptual Illustrator'}, {'name': 'Jonas Kirk', 'id': '1386906', 'role': 'Construction Coordinator'}, {'name': 'Hilary Ament', 'id': '6355987', 'role': 'Graphic Designer'}, {'name': 'Ruth De Jong', 'id': '1299194', 'role': 'Production Design'}, {'name': 'Larry Dias', 'id': '21984', 'role': 'Set Decoration'}, {'name': 'Olivia Dibs', 'id': '3880571', 'role': 'Set Decoration Buyer'}, {'name': 'Chris Cortner', 'id': '2583980', 'role': 'Set Designer'}, {'name': 'Colin Sieburgh', 'id': '3119240', 'role': 'Set Designer'}, {'name': 'Forest P. Fischer', 'id': '1395432', 'role': 'Set Designer'}, {'name': 'Jane Wuu', 'id': '1411509', 'role': 'Set Designer'}, {'name': 'Jim Hewitt', 'id': '1068055', 'role': 'Set Designer'}, {'name': 'John Isaac Watters', 'id': '2634223', 'role': 'Set Designer'}, {'name': 'Robert Andrew Johnson', 'id': '1376893', 'role': 'Set Designer'}, {'name': 'Robert Woodruff', 'id': '14762', 'role': 'Set Designer'}, {'name': 'Sarah Forrest', 'id': '1333930', 'role': 'Set Designer'}, {'name': 'Sam Tung', 'id': '1844662', 'role': 'Storyboard Artist'}, {'name': 'Andrew Palmer', 'id': '1546028', 'role': 'Supervising Art Director'}, {'name': 'Samantha Englender', 'id': '1849421', 'role': 'Supervising Art Director'}, {'name': 'Matt Curtis', 'id': '1665616', 'role': 'Title Designer'}, {'name': 'Ryan Monro', 'id': '1826925', 'role': 'Dolly Grip'}, {'name': 'Keith B. Davis', 'id': '1608765', 'role': 'First Assistant ""A"" Camera'}, {'name': 'Sergius Nafa', 'id': '2066263', 'role': 'First Assistant ""B"" Camera'}, {'name': 'Kyle Carden', 'id': '1699147', 'role': 'Key Grip'}, {'name': 'David Keighley', 'id': '1470344', 'role': 'Other'}, {'name': 'Patricia Keighley', 'id': '6363637', 'role': 'Other'}, {'name': 'Emily Amos', 'id': '3049377', 'role': 'Second Assistant ""A"" Camera'}, {'name': 'Jackson Davis', 'id': '6450881', 'role': 'Second Assistant ""B"" Camera'}, {'name': 'James Goldman', 'id': '1473448', 'role': 'Camera Operator, Steadicam Operator'}, {'name': 'Melinda Sue Gordon', 'id': '1324652', 'role': 'Still Photographer'}, {'name': 'Dena Thanopoulos', 'id': '3868384', 'role': 'Costume Supervisor'}, {'name': 'Jo Kissack Folsom', 'id': '1253687', 'role': 'Costume Supervisor'}, {'name': 'Rebekka Jónsdóttir', 'id': '2354363', 'role': 'Costume Supervisor'}, {'name': 'Sandra Sotiriou', 'id': '1429112', 'role': 'Costume Supervisor'}, {'name': 'Sigurbjörg Stefánsdóttir', 'id': '5262980', 'role': 'Costume Supervisor'}, {'name': 'Vanessa Crane', 'id': '6451023', 'role': 'Costume Supervisor'}, {'name': 'Zineb El Idrissi', 'id': '2326699', 'role': 'Costume Supervisor'}, {'name': 'Gloria Pasqua Casny', 'id': '1409817', 'role': 'Hair Department Head'}, {'name': 'Luisa Abel', 'id': '1322015', 'role': 'Makeup Department Head'}, {'name': 'Ashley Beck', 'id': '3557752', 'role': 'Fight Choreographer'}, {'name': 'David Keighley', 'id': '1470344', 'role': 'In Memory Of'}, {'name': 'Neil Andrea', 'id': '2018631', 'role': 'Marine Coordinator'}, {'name': 'Homer', 'id': '9812', 'role': 'Poem'}, {'name': 'Tina Anderson', 'id': '1400529', 'role': 'Post Production Supervisor'}, {'name': 'George Cottle', 'id': '1081074', 'role': 'Stunt Coordinator'}, {'name': 'Adam Lytle', 'id': '1735559', 'role': 'Stunts'}, {'name': 'Alec Back', 'id': '3057436', 'role': 'Stunts'}, {'name': 'Alessandro Xavier De Silva', 'id': '4252471', 'role': 'Stunts'}, {'name': 'Alex Sie', 'id': '1843272', 'role': 'Stunts'}, {'name': 'Alfred Hsing', 'id': '1110537', 'role': 'Stunts'}, {'name': 'Alice Ford', 'id': '1268074', 'role': 'Stunts'}, {'name': 'Alicia Vela-Bailey', 'id': '1186027', 'role': 'Stunts'}, {'name': 'Andrea Giglio', 'id': '3433921', 'role': 'Stunts'}, {'name': 'Anisha Gibbs', 'id': '1674163', 'role': 'Stunts'}, {'name': 'Anthony N.', 'id': '1310386', 'role': 'Stunts'}, {'name': 'Ardeshir Radpour', 'id': '1562427', 'role': 'Stunts'}, {'name': 'Austin Priester', 'id': '98810', 'role': 'Stunts'}, {'name': 'Ben Aycrigg', 'id': '1635193', 'role': 'Stunts'}, {'name': 'Benoît Fabre', 'id': '1459778', 'role': 'Stunts'}, {'name': 'Boris Martinez', 'id': '1275797', 'role': 'Stunts'}, {'name': 'Charlie Spooner', 'id': '6450985', 'role': 'Stunts'}, {'name': 'Christopher Tomkins', 'id': '5666269', 'role': 'Stunts'}, {'name': 'Christopher Troy', 'id': '1723526', 'role': 'Stunts'}, {'name': 'Cody Banta', 'id': '1853442', 'role': 'Stunts'}, {'name': 'Colby Lemmo', 'id': '1743025', 'role': 'Stunts'}, {'name': 'Craig Henningsen', 'id': '1334321', 'role': 'Stunts'}, {'name': 'Dan Brown', 'id': '1535095', 'role': 'Stunts'}, {'name': 'Dan Dargan Carter', 'id': '2896832', 'role': 'Stunts'}, {'name': 'Dan Mast', 'id': '2047173', 'role': 'Stunts'}, {'name': 'Dane DiLiegro', 'id': '3158773', 'role': 'Stunts'}, {'name': 'Daniel Arrias', 'id': '1340940', 'role': 'Stunts'}, {'name': 'David St. Pierre', 'id': '2007764', 'role': 'Stunts'}, {'name': 'Devyn Dalton', 'id': '1164341', 'role': 'Stunts'}, {'name': 'Dilu Miah', 'id': '4448376', 'role': 'Stunts'}, {'name': 'Dom Dumaresq', 'id': '3131374', 'role': 'Stunts'}, {'name': 'Dominique Elijah Smith', 'id': '2001405', 'role': 'Stunts'}, {'name': 'Donny Carrington', 'id': '1769802', 'role': 'Stunts'}, {'name': 'Doren John Farmer', 'id': '3528058', 'role': 'Stunts'}, {'name': 'Eduardo Gago Muñoz', 'id': '2423287', 'role': 'Stunts'}, {'name': 'Eduardo Xavier De Silva', 'id': '6450969', 'role': 'Stunts'}, {'name': 'Eldredd Wolf', 'id': '1715852', 'role': 'Stunts'}, {'name': 'Elliott Allison', 'id': '4164422', 'role': 'Stunts'}, {'name': 'Elliott Cooper', 'id': '5311769', 'role': 'Stunts'}, {'name': 'Fernando Martín Maestro', 'id': '4087362', 'role': 'Stunts'}, {'name': 'Fran Berenguer', 'id': '3212974', 'role': 'Stunts'}, {'name': 'Gabriele Ragusa', 'id': '2019203', 'role': 'Stunts'}, {'name': 'Gabriele Scilla', 'id': '2161380', 'role': 'Stunts'}, {'name': 'George Crayton', 'id': '1900169', 'role': 'Stunts'}, {'name': 'Gianluigi Scilla', 'id': '2277909', 'role': 'Stunts'}, {'name': 'Grégory Nolbas', 'id': '3505064', 'role': 'Stunts'}, {'name': 'Hasit Savani', 'id': '2309182', 'role': 'Stunts'}, {'name': 'Hrafn Thrainsson', 'id': '4706359', 'role': 'Stunts'}, {'name': 'Ignacio Herráez', 'id': '1607879', 'role': 'Stunts'}, {'name': 'Iidebrando Rodrigues Magano', 'id': '6450946', 'role': 'Stunts'}, {'name': 'Imène Benamrouche', 'id': '3525447', 'role': 'Stunts'}, {'name': 'Indija Anderson', 'id': '6450887', 'role': 'Stunts'}, {'name': 'Ingibjörg Helga Arnþórsdóttir Imma', 'id': '3563389', 'role': 'Stunts'}, {'name': 'Jacob Hugghins', 'id': '2212708', 'role': 'Stunts'}, {'name': 'Jade Quon', 'id': '1619994', 'role': 'Stunts'}, {'name': 'Jake Osborn', 'id': '3177695', 'role': 'Stunts'}, {'name': 'Jamal Duff', 'id': '74931', 'role': 'Stunts'}, {'name': 'James Newman', 'id': '2555392', 'role': 'Stunts'}, {'name': 'Jawed Berni', 'id': '1265906', 'role': 'Stunts'}, {'name': 'Jess King', 'id': '2025753', 'role': 'Stunts'}, {'name': 'Joey van Rijthoven', 'id': '3662474', 'role': 'Stunts'}, {'name': 'John Duff', 'id': '159482', 'role': 'Stunts'}, {'name': 'John Nania', 'id': '1696390', 'role': 'Stunts'}, {'name': 'John Sharpe', 'id': '1632582', 'role': 'Stunts'}, {'name': 'Jonah Collins', 'id': '6450901', 'role': 'Stunts'}, {'name': 'Jonny James', 'id': '2752069', 'role': 'Stunts'}, {'name': 'Josh Dyer', 'id': '1502469', 'role': 'Stunts'}, {'name': 'Juliana Potter', 'id': '2161465', 'role': 'Stunts'}, {'name': 'Jérémie Vigot', 'id': '2394270', 'role': 'Stunts'}, {'name': 'Jón Viðar Arnþórsson', 'id': '79838', 'role': 'Stunts'}, {'name': 'Keil Oakley Zepernick', 'id': '1371293', 'role': 'Stunts'}, {'name': 'Kelsie Turner', 'id': '4581464', 'role': 'Stunts'}, {'name': 'Kosey Baskin', 'id': '3752966', 'role': 'Stunts'}, {'name': 'Laura Vörtler', 'id': '2332953', 'role': 'Stunts'}, {'name': 'Lauren Shaw', 'id': '1550831', 'role': 'Stunts'}, {'name': 'Lauriane Rouault', 'id': '2927525', 'role': 'Stunts'}, {'name': 'Letizia Fabbri', 'id': '4718333', 'role': 'Stunts'}, {'name': 'Luke Scott', 'id': '1278128', 'role': 'Stunts'}, {'name': 'Marie Fink', 'id': '1826944', 'role': 'Stunts'}, {'name': 'Marissa Labog', 'id': '1331887', 'role': 'Stunts'}, {'name': 'Mark Aaron Wagner', 'id': '1622657', 'role': 'Stunts'}, {'name': 'Mark Norby', 'id': '1276819', 'role': 'Stunts'}, {'name': 'Markie Farnsley', 'id': '1736940', 'role': 'Stunts'}, {'name': 'Martin De Boer', 'id': '1452866', 'role': 'Stunts'}, {'name': 'Matt Baiamonte', 'id': '5830735', 'role': 'Stunts'}, {'name': 'Matt Fraser', 'id': '6450939', 'role': 'Stunts'}, {'name': 'Matt Mullins', 'id': '1042114', 'role': 'Stunts'}, {'name': 'Matt Symonds', 'id': '2545369', 'role': 'Stunts'}, {'name': 'Max Daniels', 'id': '175600', 'role': 'Stunts'}, {'name': 'Mehrzad Asgi-Kermani', 'id': '3505011', 'role': 'Stunts'}, {'name': 'Nadia Hansell', 'id': '2309179', 'role': 'Stunts'}, {'name': 'Natalia Minguez Vergara', 'id': '6451018', 'role': 'Stunts'}, {'name': 'Natalia Vermi', 'id': '6437103', 'role': 'Stunts'}, {'name': 'Neri Orland Dragon Sesti', 'id': '6450958', 'role': 'Stunts'}, {'name': 'Nico Woulard', 'id': '1457917', 'role': 'Stunts'}, {'name': 'Oleg Podobin', 'id': '2441229', 'role': 'Stunts'}, {'name': 'Oliver Ward', 'id': '4931142', 'role': 'Stunts'}, {'name': 'Olly Lloyd', 'id': '5371320', 'role': 'Stunts'}, {'name': 'Otto Nyholm', 'id': '2502389', 'role': 'Stunts'}, {'name': 'Paul Darnell', 'id': '1635199', 'role': 'Stunts'}, {'name': 'Paul Lowe', 'id': '1579305', 'role': 'Stunts'}, {'name': 'Phill Martin', 'id': '1905687', 'role': 'Stunts'}, {'name': 'R.C. Ormond', 'id': '1378647', 'role': 'Stunts'}, {'name': 'Ralf Koch', 'id': '2057219', 'role': 'Stunts'}, {'name': 'Ray Siegle', 'id': '1340941', 'role': 'Stunts'}, {'name': 'Rebeca Carreño Enebral', 'id': '6450925', 'role': 'Stunts'}, {'name': 'Remi Bakkar', 'id': '3160551', 'role': 'Stunts'}, {'name': 'Richard King', 'id': '1172813', 'role': 'Stunts'}, {'name': 'Richard Lee Warren', 'id': '1576507', 'role': 'Stunts'}, {'name': 'Rocco Maria Franco', 'id': '3526446', 'role': 'Stunts'}, {'name': 'Ross Kohnstam', 'id': '1870912', 'role': 'Stunts'}, {'name': 'Ryan Stuart', 'id': '1426479', 'role': 'Stunts'}, {'name': 'Samuel Le', 'id': '1080216', 'role': 'Stunts'}, {'name': 'Shahaub Roudbari', 'id': '1290936', 'role': 'Stunts'}, {'name': 'Shayan Safar', 'id': '5539164', 'role': 'Stunts'}, {'name': 'Stephen Adentan', 'id': '5273633', 'role': 'Stunts'}, {'name': 'Tadashi Ito Gonzales', 'id': '4982361', 'role': 'Stunts'}, {'name': 'Terrence Julien', 'id': '1891942', 'role': 'Stunts'}, {'name': 'Theo Kypri', 'id': '202955', 'role': 'Stunts'}, {'name': 'Thomas DuPont', 'id': '169691', 'role': 'Stunts'}, {'name': 'Timothy Eulich', 'id': '1367516', 'role': 'Stunts'}, {'name': 'Tiola Gleeson', 'id': '5912830', 'role': 'Stunts'}, {'name': 'Tom Rodgers', 'id': '1826756', 'role': 'Stunts'}, {'name': 'Trevor Morgan', 'id': '4005059', 'role': 'Stunts'}, {'name': 'Troy Castaneda', 'id': '3198665', 'role': 'Stunts'}, {'name': 'Urs Inauen', 'id': '2057274', 'role': 'Stunts'}, {'name': 'Valentin Raileanu', 'id': '3683137', 'role': 'Stunts'}, {'name': 'Vittorio Verdirosi', 'id': '2536913', 'role': 'Stunts'}, {'name': 'Vladimir &quot;Furdo&quot; Furdik', 'id': '1074616', 'role': 'Stunts'}, {'name': 'Zack Duhame', 'id': '186573', 'role': 'Stunts'}, {'name': 'Ángel Gómez de la Torre', 'id': '2851513', 'role': 'Stunts'}, {'name': 'Jonathan Nolan', 'id': '527', 'role': 'Thanks'}, {'name': 'Redouane Ouadi', 'id': '5392456', 'role': 'Transportation Coordinator'}, {'name': 'Eric Glasser', 'id': '1728293', 'role': 'First Assistant Director'}, {'name': 'Gwyn Sannia', 'id': '1832739', 'role': 'First Assistant Director'}, {'name': 'Nilo Otero', 'id': '1566280', 'role': 'First Assistant Director'}, {'name': 'Yann Mari Faget', 'id': '1867157', 'role': 'First Assistant Director'}, {'name': 'Steve Gehrke', 'id': '1367508', 'role': 'Script Supervisor'}, {'name': 'Zack Smith', 'id': '1463292', 'role': 'Second Assistant Director'}, {'name': 'Lance Spindler', 'id': '2191843', 'role': 'Color Timer'}, {'name': 'Jennifer Lame', 'id': '1113553', 'role': 'Editor'}, {'name': 'Andy Thompson', 'id': '1846020', 'role': 'Co-Producer'}, {'name': 'Helen Medrano', 'id': '1697630', 'role': 'Co-Producer'}, {'name': 'Thomas Hayslip', 'id': '1417407', 'role': 'Executive Producer'}, {'name': 'Erik Paoletti', 'id': '1574136', 'role': 'Line Producer'}, {'name': 'Hjörtur Grétarsson', 'id': '1666174', 'role': 'Line Producer'}, {'name': 'Kostas Raftopoulos', 'id': '1730826', 'role': 'Line Producer'}, {'name': 'Leifur B. Dagfinnsson', 'id': '1664405', 'role': 'Line Producer'}, {'name': 'Zakaria Alaoui', 'id': '77511', 'role': 'Line Producer'}, {'name': 'Julia Renner', 'id': '6451082', 'role': 'Location Manager'}, {'name': 'Christopher Nolan', 'id': '525', 'role': 'Producer'}, {'name': 'Emma Thomas', 'id': '556', 'role': 'Producer'}, {'name': 'Andrew Catania', 'id': '2945231', 'role': 'Production Supervisor'}, {'name': 'Danny Triphook', 'id': '2660044', 'role': 'Unit Production Manager'}, {'name': 'Giannis Nikoletos', 'id': '2932092', 'role': 'Unit Production Manager'}, {'name': 'Guðrún Lilja Magnúsdóttir', 'id': '5917439', 'role': 'Unit Production Manager'}, {'name': 'Karen Ramirez', 'id': '928136', 'role': 'Unit Production Manager'}, {'name': 'Emma Present', 'id': '2097320', 'role': 'Dialogue Editor'}, {'name': 'Jason W. Freeman', 'id': '3373385', 'role': 'Dialogue Editor'}, {'name': 'Dan O&#39;Connell', 'id': '1338372', 'role': 'Foley Artist'}, {'name': 'John T. Cucci', 'id': '1367493', 'role': 'Foley Artist'}, {'name': 'Jack Cucci', 'id': '2127274', 'role': 'Foley Mixer'}, {'name': 'Mikaela Padilla', 'id': '6451072', 'role': 'Foley Mixer'}, {'name': 'Callum Armstrong', 'id': '3516884', 'role': 'Music'}, {'name': 'Rosa Fragorapti', 'id': '6348256', 'role': 'Music'}, {'name': 'Alex Gibson', 'id': '1403490', 'role': 'Music Editor'}, {'name': 'Felipe Pacheco', 'id': '2589340', 'role': 'Music Editor'}, {'name': 'Serena Göransson', 'id': '1998503', 'role': 'Music Score Producer'}, {'name': 'Ludwig Göransson', 'id': '928158', 'role': 'Original Music Composer, Songs'}, {'name': 'Christopher Nolan', 'id': '525', 'role': 'Songs'}, {'name': 'James Blake', 'id': '2356303', 'role': 'Songs'}, {'name': 'Travis Scott', 'id': '1978406', 'role': 'Songs'}, {'name': 'Amalía Sif Jessen', 'id': '5476755', 'role': 'Sound Assistant'}, {'name': 'Angelo Palazzo', 'id': '1401135', 'role': 'Sound Effects Editor'}, {'name': 'David Grimaldi', 'id': '113051', 'role': 'Sound Effects Editor'}, {'name': 'Jessie Pariseau', 'id': '1435643', 'role': 'Sound Effects Editor'}, {'name': 'Ken McGill', 'id': '1669138', 'role': 'Sound Effects Editor'}, {'name': 'Lee Gilmore', 'id': '1360099', 'role': 'Sound Effects Editor'}, {'name': 'Willie D. Burton', 'id': '1546115', 'role': 'Sound Mixer'}, {'name': 'Gary Rizzo', 'id': '138618', 'role': 'Sound Re-Recording Mixer'}, {'name': 'Kevin O&#39;Connell', 'id': '1378171', 'role': 'Sound Re-Recording Mixer'}, {'name': 'David V. Butler', 'id': '1357059', 'role': 'Supervising ADR Editor, Supervising Dialogue Editor'}, {'name': 'Craig Henighan', 'id': '1340345', 'role': 'Supervising Sound Editor'}, {'name': 'Gareth Wingrove', 'id': '2014534', 'role': 'Special Effects Supervisor'}, {'name': 'Scott R. Fisher', 'id': '1357062', 'role': 'Special Effects Supervisor'}, {'name': 'Mike Chambers', 'id': '1155668', 'role': 'Visual Effects Producer'}, {'name': 'Andrew Jackson', 'id': '1661944', 'role': 'Visual Effects Supervisor'}, {'name': 'Andrew Lockley', 'id': '1417828', 'role': 'Visual Effects Supervisor'}, {'name': 'Giacomo Mineo', 'id': '2010392', 'role': 'Visual Effects Supervisor'}]",
1148365,Matchbox the Movie,2026,"['Action', 'Comedy', 'Adventure']",127,79,301,"When a group of former childhood friends reconnect, their reunion takes a wild turn as they stumble upon a dangerous international plot—and must save the world.",Released,English,,,"[{'name': 'Sam Hargrave', 'id': '1120883', 'role': 'Director'}, {'name': 'David Coggeshall', 'id': '156947', 'role': 'Writer'}]","[{'name': 'John Cena', 'id': '56446', 'role': 'Sean'}, {'name': 'Jessica Biel', 'id': '10860', 'role': 'Aimee'}, {'name': 'Arturo Castro', 'id': '1457999', 'role': 'Ted'}, {'name': 'Sam Richardson', 'id': '1429453', 'role': 'Crosby'}, {'name': 'Teyonah Parris', 'id': '970219', 'role': 'Charmaine'}, {'name': 'Danai Gurira', 'id': '82104', 'role': 'Helen'}, {'name': 'Golshifteh Farahani', 'id': '229932', 'role': 'Robbie'}, {'name': 'Corey Stoll', 'id': '74541', 'role': 'Mosier'}, {'name': 'Daniel Bernhardt', 'id': '9452', 'role': 'Falko'}]","[{'name': 'Hajnes Balint', 'id': '4216595', 'role': 'Art Department Coordinator'}, {'name': 'Francesc Masso', 'id': '2362452', 'role': 'Art Direction'}, {'name': 'Melkior Serdarevic', 'id': '2659290', 'role': 'Art Direction'}, {'name': 'Franciska Hutter', 'id': '4176777', 'role': 'Assistant Art Director'}, {'name': 'Nelli Molnár', 'id': '4523054', 'role': 'Assistant Art Director'}, {'name': 'Zsuzsanna Annus', 'id': '6537046', 'role': 'Assistant Art Director'}, {'name': 'Alexandra Császár', 'id': '6537056', 'role': 'Assistant Set Decoration'}, {'name': 'Attila Kiss', 'id': '1350017', 'role': 'Assistant Set Decoration'}, {'name': 'Chris Rosewarne', 'id': '2040337', 'role': 'Concept Artist'}, {'name': 'Robert Cowper', 'id': '23453', 'role': 'Other'}, {'name': 'Peter Wenham', 'id': '16733', 'role': 'Production Design'}, {'name': 'Andrew Orlando', 'id': '1337453', 'role': 'Property Master'}, {'name': 'Zoltán Nagy', 'id': '6537061', 'role': 'Property Master'}, {'name': 'Missy Parker', 'id': '1351274', 'role': 'Set Decoration'}, {'name': 'Roxana A. Balogh', 'id': '5629290', 'role': 'Set Decoration'}, {'name': 'Eszter Huszár', 'id': '5162132', 'role': 'Set Designer'}, {'name': 'John Fox', 'id': '1248005', 'role': 'Storyboard Artist'}, {'name': 'Rob Ballantyne', 'id': '1548533', 'role': 'Storyboard Artist'}, {'name': 'Tyler Gibb', 'id': '1445714', 'role': 'Storyboard Artist'}, {'name': 'Adam Squires', 'id': '1650813', 'role': 'Supervising Art Director'}, {'name': 'Randall Balsmeyer', 'id': '15435', 'role': 'Title Designer'}, {'name': 'Gerardo González', 'id': '1607247', 'role': '""B"" Camera Operator'}, {'name': 'Dániel Reich', 'id': '1307658', 'role': '""C"" Camera Operator'}, {'name': 'Krisztián Dócs', 'id': '6098541', 'role': 'Additional Second Assistant Camera'}, {'name': 'Dylan Goss', 'id': '91122', 'role': 'Aerial Director of Photography'}, {'name': 'Daniel Szolnoki', 'id': '6098608', 'role': 'Camera Trainee'}, {'name': 'Roland Krivács', 'id': '6537089', 'role': 'Camera Trainee'}, {'name': 'Zsófia Csenge Szabó', 'id': '6537086', 'role': 'Camera Trainee'}, {'name': 'Attila Tumbász', 'id': '2730174', 'role': 'Digital Imaging Technician'}, {'name': 'Pedro Luque', 'id': '486330', 'role': 'Director of Photography'}, {'name': 'Lukas Kosata', 'id': '6537092', 'role': 'Drone Pilot'}, {'name': 'Chris Summers', 'id': '1533520', 'role': 'First Assistant ""A"" Camera'}, {'name': 'Srdjan Milojevic', 'id': '6537067', 'role': 'First Assistant ""B"" Camera'}, {'name': 'Dániel Benkő', 'id': '4940980', 'role': 'First Assistant ""C"" Camera'}, {'name': 'Attila Szücs', 'id': '1915357', 'role': 'Key Grip'}, {'name': 'András Kásai', 'id': '3351942', 'role': 'Second Assistant ""A"" Camera'}, {'name': 'Gáspár Vesztergombi', 'id': '6537073', 'role': 'Second Assistant ""B"" Camera'}, {'name': 'Attila Négyesy', 'id': '5770540', 'role': 'Second Assistant ""C"" Camera'}, {'name': 'Greg Baldi', 'id': '1357064', 'role': 'Second Unit Director of Photography'}, {'name': 'Jasin Boland', 'id': '1392718', 'role': 'Still Photographer'}, {'name': 'Bettina Tilai', 'id': '3505103', 'role': 'Costume Coordinator'}, {'name': 'Denise Wingate', 'id': '21004', 'role': 'Costume Design'}, {'name': 'Derek Sullivan', 'id': '1304618', 'role': 'Costume Supervisor'}, {'name': 'Éva Kuzma', 'id': '2115233', 'role': 'Costume Supervisor'}, {'name': 'Ferencné Tóth', 'id': '6537114', 'role': 'Costumer'}, {'name': 'Katerina Csomor', 'id': '2984971', 'role': 'Costumer'}, {'name': 'Laura Lanczki', 'id': '6537111', 'role': 'Costumer'}, {'name': 'Lilianna Jenovac', 'id': '6537107', 'role': 'Costumer'}, {'name': 'Mira Bozsits', 'id': '6098865', 'role': 'Costumer'}, {'name': 'Máté Jáger', 'id': '6537109', 'role': 'Costumer'}, {'name': 'Virág Nyári', 'id': '6537112', 'role': 'Costumer'}, {'name': 'Viktor Nagy', 'id': '3165224', 'role': 'Hair Department Head'}, {'name': 'Zsombor Ágoston', 'id': '2115201', 'role': 'Hair Designer, Makeup Designer'}, {'name': 'Anett Vörös', 'id': '6537119', 'role': 'Hairstylist'}, {'name': 'Annie Little', 'id': '5262097', 'role': 'Hairstylist'}, {'name': 'Krisztián Kovács', 'id': '6537120', 'role': 'Hairstylist'}, {'name': 'László Pásztor', 'id': '5733454', 'role': 'Key Hair Stylist'}, {'name': 'Petra F. Kovács', 'id': '5059574', 'role': 'Key Makeup Artist'}, {'name': 'Charlene Williams', 'id': '1629725', 'role': 'Makeup Artist'}, {'name': 'Danielle Johnally', 'id': '6537118', 'role': 'Hairstylist, Makeup Artist'}, {'name': 'Hanna Máté', 'id': '3409451', 'role': 'Makeup Artist'}, {'name': 'Laura Tégely', 'id': '5131936', 'role': 'Makeup Artist'}, {'name': 'Csongor Jánosi', 'id': '6537106', 'role': 'Principal Costumer'}, {'name': 'Dóra Ábraham', 'id': '6537105', 'role': 'Principal Costumer'}, {'name': 'Iván Pohárnok', 'id': '1418508', 'role': 'Prosthetic Designer'}, {'name': 'Ferencné Beke', 'id': '6537116', 'role': 'Seamstress'}, {'name': 'Krisztina Göcz', 'id': '6537117', 'role': 'Seamstress'}, {'name': 'Norbert Barna', 'id': '5135516', 'role': 'Truck Supervisor'}, {'name': 'Nikiya Mathis', 'id': '1137379', 'role': 'Wig Designer'}, {'name': 'Antonio Di Iorio', 'id': '2742380', 'role': 'Additional Music'}, {'name': 'Chris Ryan', 'id': '1780751', 'role': 'Additional Music'}, {'name': 'Evan Goldman', 'id': '1090381', 'role': 'Additional Music'}, {'name': 'Halli Cauthery', 'id': '1203790', 'role': 'Additional Music'}, {'name': 'Árpád Halász', 'id': '1784619', 'role': 'Animal Coordinator'}, {'name': 'Iván Magdus', 'id': '6537065', 'role': 'Armorer'}, {'name': 'Zsolt Bubla', 'id': '6537066', 'role': 'Armorer'}, {'name': 'Attila Szalma', 'id': '2942689', 'role': 'CG Supervisor'}, {'name': 'David Bemi', 'id': '2161835', 'role': 'CG Supervisor'}, {'name': 'Jonathan Ravagnani', 'id': '2616666', 'role': 'CG Supervisor'}, {'name': 'Nick Abcarian', 'id': '6537244', 'role': 'CG Supervisor'}, {'name': 'Oliver Hearsey', 'id': '5469044', 'role': 'CG Supervisor'}, {'name': 'Petr Marek', 'id': '5363720', 'role': 'CG Supervisor'}, {'name': 'Julia Colicchio', 'id': '5089862', 'role': 'Charge Scenic Artist'}, {'name': 'Katia Bokor', 'id': '1635844', 'role': 'Dialect Coach'}, {'name': 'Talaat Abdelwahab', 'id': '3486111', 'role': 'Dialect Coach'}, {'name': 'Adam Paschke', 'id': '2147252', 'role': 'Digital Effects Producer'}, {'name': 'Jaromír Šedina', 'id': '1398934', 'role': 'Drone Operator'}, {'name': 'Hetal Jain', 'id': '1399314', 'role': 'Executive Visual Effects Producer'}, {'name': 'Shawn Walsh', 'id': '1400403', 'role': 'Executive Visual Effects Producer'}, {'name': 'David Conk', 'id': '1309899', 'role': 'Fight Choreographer'}, {'name': 'Russell Cannon', 'id': '1548852', 'role': 'Other'}, {'name': 'Frédéric North', 'id': '1738113', 'role': 'Aerial Coordinator, Pilot'}, {'name': 'Bella Maxwell', 'id': '5921160', 'role': 'Post Production Assistant'}, {'name': 'Csaba Tóth', 'id': '2354451', 'role': 'Special Effects Coordinator'}, {'name': 'Roman Remer', 'id': '4559228', 'role': 'Special Effects Coordinator'}, {'name': 'Domonkos Párdányi', 'id': '1392635', 'role': 'Stunt Coordinator'}, {'name': 'Shane Habberstad', 'id': '1530533', 'role': 'Stunt Coordinator'}, {'name': 'Altamiro Brasilino Da Silva Jr.', 'id': '6537024', 'role': 'Stunt Double'}, {'name': 'Amanda Bradley', 'id': '2282383', 'role': 'Stunt Double'}, {'name': 'Attila Kosztor', 'id': '2292183', 'role': 'Stunt Double'}, {'name': 'Dávid Perei', 'id': '6537028', 'role': 'Stunt Double'}, {'name': 'Horace Knight Jr.', 'id': '1746960', 'role': 'Stunt Double'}, {'name': 'Joe Dryden', 'id': '1635201', 'role': 'Stunt Double'}, {'name': 'Jordan Morrison', 'id': '6537025', 'role': 'Stunt Double'}, {'name': 'Justin Howell', 'id': '1849385', 'role': 'Stunt Double'}, {'name': 'Kevin Waterman', 'id': '1309903', 'role': 'Stunt Double'}, {'name': 'Manuela Cauxeiro', 'id': '3505015', 'role': 'Stunt Double'}, {'name': 'Maria Hippolyte', 'id': '1979172', 'role': 'Stunt Double'}, {'name': 'Nadia Lorencz', 'id': '2928977', 'role': 'Stunt Double'}, {'name': 'Richárd Nagy', 'id': '1844193', 'role': 'Stunt Double'}, {'name': 'Spencer Thomas', 'id': '1812570', 'role': 'Stunt Double'}, {'name': 'Viktória Bauer', 'id': '3515830', 'role': 'Stunt Double'}, {'name': 'Alistair Whitton', 'id': '1634083', 'role': 'Stunt Driver'}, {'name': 'Attila Paldeak', 'id': '5206082', 'role': 'Stunt Driver'}, {'name': 'Bence Bauer', 'id': '3495286', 'role': 'Stunt Driver'}, {'name': 'Cody Mackie', 'id': '3210016', 'role': 'Stunt Driver'}, {'name': 'Csaba Erdõs', 'id': '3521893', 'role': 'Stunt Driver'}, {'name': 'Ele Bardha', 'id': '76674', 'role': 'Stunt Driver'}, {'name': 'Frigyes Turan', 'id': '5989655', 'role': 'Stunt Driver'}, {'name': 'Gabor Kismarthy', 'id': '3345221', 'role': 'Stunt Driver'}, {'name': 'György Kökényesi', 'id': '3521887', 'role': 'Stunt Driver'}, {'name': 'Jason Tubbs', 'id': '2762067', 'role': 'Stunt Driver'}, {'name': 'Jef Groff', 'id': '1203114', 'role': 'Stunt Driver'}, {'name': 'Karl Van Moorsel', 'id': '2047180', 'role': 'Stunt Driver'}, {'name': 'Krisztián Botka', 'id': '2069542', 'role': 'Stunt Driver'}, {'name': 'Marcell Mázsári', 'id': '4537338', 'role': 'Stunt Driver'}, {'name': 'Mark Tearle', 'id': '4045193', 'role': 'Stunt Driver'}, {'name': 'Martin Nagy', 'id': '5253451', 'role': 'Stunt Driver'}, {'name': 'Martin Semerád', 'id': '2899665', 'role': 'Stunt Driver'}, {'name': 'Mihaly Gåbor Dylski', 'id': '2487283', 'role': 'Stunt Driver'}, {'name': 'Oszkár Bócsik', 'id': '5989651', 'role': 'Stunt Driver'}, {'name': 'Tamás Hagyó', 'id': '2069533', 'role': 'Stunt Driver'}, {'name': 'Zsolt Gonda', 'id': '1974600', 'role': 'Supervising Armorer'}, {'name': 'Balázs Gyökösi', 'id': '6537129', 'role': 'Transportation Co-Captain'}, {'name': 'Soma Benke', 'id': '2168177', 'role': 'Transportation Captain, Transportation Coordinator'}, {'name': 'Alexandra Szüczs', 'id': '1471612', 'role': 'Unit Publicist'}, {'name': 'Larry Garrison', 'id': '1399643', 'role': 'Unit Publicist'}, {'name': 'David Massachi', 'id': '1435247', 'role': 'Visual Effects Editor'}, {'name': 'Matt Garner', 'id': '115099', 'role': 'Visual Effects Editor'}, {'name': 'Red Charyszyn', 'id': '4587899', 'role': 'Visual Effects Editor'}, {'name': 'Justin Muller', 'id': '2045537', 'role': 'First Assistant Director'}, {'name': 'Roxana Szarisz', 'id': '1844186', 'role': 'First Assistant Director'}, {'name': 'Andra Barbuica', 'id': '1346957', 'role': 'Script Supervisor'}, {'name': 'Boglárka Móricz', 'id': '4101596', 'role': 'Second Assistant Director'}, {'name': 'Joshua Watkins', 'id': '1812041', 'role': 'Second Assistant Director'}, {'name': 'Daniel Hargrave', 'id': '1825883', 'role': 'Second Unit Director'}, {'name': 'Anne Sirois', 'id': '1194070', 'role': 'Second Unit First Assistant Director'}, {'name': 'Kristóf Lázár', 'id': '6537131', 'role': 'Second Unit First Assistant Director'}, {'name': 'Matt Garner', 'id': '115099', 'role': 'Additional Editor'}, {'name': 'Ruthie Aslan', 'id': '1626416', 'role': 'Additional Editor'}, {'name': 'Michael Hatzer', 'id': '1560110', 'role': 'Digital Colorist'}, {'name': 'Dirk Westervelt', 'id': '71148', 'role': 'Editor'}, {'name': 'Michael Wooldridge', 'id': '1843820', 'role': 'First Assistant Editor'}, {'name': 'Zsófia Ördög', 'id': '2592773', 'role': 'First Assistant Editor'}, {'name': 'Justin Allison', 'id': '2385894', 'role': 'Online Editor'}, {'name': 'Balázs Vákár', 'id': '1791332', 'role': 'Chief Lighting Technician'}, {'name': 'Florin Mihalache', 'id': '1543706', 'role': 'Chief Lighting Technician'}, {'name': 'Arvid Schneider', 'id': '1528034', 'role': 'Lighting Supervisor'}, {'name': 'Peter Pamela Rose', 'id': '1844804', 'role': 'ADR Voice Casting'}, {'name': 'Adrienn Makk', 'id': '6537094', 'role': 'Assistant Production Coordinator'}, {'name': 'Balázs Forest Török', 'id': '6537096', 'role': 'Assistant Production Coordinator'}, {'name': 'András Novák-Gornyák', 'id': '3505089', 'role': 'Assistant Production Manager'}, {'name': 'Brad Rohrer', 'id': '2632929', 'role': 'Associate Producer'}, {'name': 'Hiba Absar', 'id': '6537017', 'role': 'Associate Producer'}, {'name': 'Mindy Marin', 'id': '6044', 'role': 'Casting'}, {'name': 'Sophie Holland', 'id': '2194118', 'role': 'Casting'}, {'name': 'Frankie Fearis', 'id': '4509999', 'role': 'Casting Associate'}, {'name': 'Kara Lipson', 'id': '52456', 'role': 'Casting Associate'}, {'name': 'Anthony J. Vorhies', 'id': '2079061', 'role': 'Co-Producer, Unit Production Manager'}, {'name': 'Shelby Malone', 'id': '92749', 'role': 'Co-Producer'}, {'name': 'Holler Ákos', 'id': '6098507', 'role': 'Data Management Technician'}, {'name': 'Adam Goodman', 'id': '25457', 'role': 'Executive Producer'}, {'name': 'Elizabeth Bassin', 'id': '5450993', 'role': 'Executive Producer'}, {'name': 'Gergö Balika', 'id': '1697987', 'role': 'Executive Producer'}, {'name': 'Howard Ellis', 'id': '1245922', 'role': 'Executive Producer'}, {'name': 'Sam Hargrave', 'id': '1120883', 'role': 'Executive Producer'}, {'name': 'Erika Tamás', 'id': '2143813', 'role': 'First Assistant Accountant'}, {'name': 'Garrett Blackard', 'id': '4766159', 'role': 'First Assistant Accountant'}, {'name': 'Mariann Rozsnyai', 'id': '6537125', 'role': 'First Assistant Accountant'}, {'name': 'Benoît Jaubert', 'id': '56835', 'role': 'Line Producer'}, {'name': 'Eszter Izsó', 'id': '1466992', 'role': 'Location Casting'}, {'name': 'Bálint Kovács', 'id': '1392664', 'role': 'Location Manager'}, {'name': 'Peter Seres', 'id': '1998430', 'role': 'Location Manager'}, {'name': 'Amy Denning Winfrey', 'id': '2157193', 'role': 'Payroll Accountant'}, {'name': 'Beáta Trimmel', 'id': '3486015', 'role': 'Payroll Accountant'}, {'name': 'Forrest Hendricks', 'id': '6144187', 'role': 'Post Production Coordinator'}, {'name': 'Dana Goldberg', 'id': '29018', 'role': 'Producer'}, {'name': 'David Ellison', 'id': '58433', 'role': 'Producer'}, {'name': 'Don Granger', 'id': '56737', 'role': 'Producer'}, {'name': 'Jules Daly', 'id': '39515', 'role': 'Producer'}, {'name': 'Robbie Brenner', 'id': '59700', 'role': 'Producer'}, {'name': 'Ynon Kreiz', 'id': '2362590', 'role': 'Producer'}, {'name': 'Gino Falla', 'id': '2249196', 'role': 'Production Accountant'}, {'name': 'Chris Bryant', 'id': '2069726', 'role': 'Production Coordinator'}, {'name': 'Miklós Barbalics', 'id': '6537040', 'role': 'Production Manager'}, {'name': 'Patrick Newall', 'id': '1193191', 'role': 'Executive Producer, Unit Production Manager'}, {'name': 'Jay Fisher', 'id': '2053457', 'role': 'Dialogue Editor'}, {'name': 'Leslie Bloome', 'id': '1372207', 'role': 'Foley Artist'}, {'name': 'Shaun Brennan', 'id': '1039265', 'role': 'Foley Artist'}, {'name': 'Connor Nagy', 'id': '2667211', 'role': 'Foley Mixer'}, {'name': 'Ryan Collison', 'id': '1337462', 'role': 'Foley Mixer'}, {'name': 'Areli Quirarte', 'id': '6536988', 'role': 'Music Supervisor'}, {'name': 'Ted Caplan', 'id': '1367505', 'role': 'Music Editor, Music Supervisor'}, {'name': 'Alex Belcher', 'id': '2012608', 'role': 'Original Music Composer'}, {'name': 'Jake O&#39;Brien', 'id': '4178294', 'role': 'Sound Editor'}, {'name': 'Alex Nomick', 'id': '3638318', 'role': 'Sound Effects Editor'}, {'name': 'David Forshee', 'id': '575691', 'role': 'Sound Effects Editor'}, {'name': 'Mariusz Glabinski', 'id': '1023984', 'role': 'Sound Effects Editor'}, {'name': 'Patrick Cicero', 'id': '1414922', 'role': 'Sound Effects Editor'}, {'name': 'Eric Ciocci', 'id': '3817042', 'role': 'Sound Engineer'}, {'name': 'Anurag Massey', 'id': '4474555', 'role': 'Sound Mix Technician'}, {'name': 'György Rajna', 'id': '1591383', 'role': 'Sound Mixer'}, {'name': 'Martin Czembor', 'id': '1122265', 'role': 'Sound Re-Recording Mixer'}, {'name': 'Lon Bender', 'id': '16736', 'role': 'Sound Designer, Sound Re-Recording Mixer, Sound Supervisor'}, {'name': 'Jeremy Mesana', 'id': '2005478', 'role': 'Animation Supervisor'}, {'name': 'Archie Dowell', 'id': '5024933', 'role': 'Compositing Supervisor'}, {'name': 'Attila Polgar', 'id': '5371206', 'role': 'Compositing Supervisor'}, {'name': 'Chun Ping Chao', 'id': '6537154', 'role': 'Compositing Supervisor'}, {'name': 'Dennis Dallen', 'id': '5371236', 'role': 'Compositing Supervisor'}, {'name': 'Jan Wagner', 'id': '5822602', 'role': 'Compositing Supervisor'}, {'name': 'Lukas Dvoracek', 'id': '6537147', 'role': 'Compositing Supervisor'}, {'name': 'Ondrej Ctibor', 'id': '2186980', 'role': 'Compositing Supervisor'}, {'name': 'Saikrishna Rimmalapudi', 'id': '6491822', 'role': 'Compositing Supervisor'}, {'name': 'Santhoshi Balasubramanian', 'id': '6537163', 'role': 'Compositing Supervisor'}, {'name': 'Tom Truscott', 'id': '2151992', 'role': 'Compositing Supervisor'}, {'name': 'Gerd Nefzer', 'id': '1530231', 'role': 'Special Effects Supervisor'}, {'name': 'Uli Nefzer', 'id': '1580667', 'role': 'Special Effects Supervisor'}, {'name': 'Dara Bruselovsky', 'id': '6110342', 'role': 'Visual Effects Producer'}, {'name': 'Haris Kruskic', 'id': '2161866', 'role': 'Visual Effects Producer'}, {'name': 'Jessica Choi', 'id': '2012530', 'role': 'Visual Effects Producer'}, {'name': 'Lenka Líkařová', 'id': '1638135', 'role': 'Visual Effects Producer'}, {'name': 'Magdalena Wolf', 'id': '1373434', 'role': 'Visual Effects Producer'}, {'name': 'Rajesh Babu', 'id': '4844369', 'role': 'Visual Effects Producer'}, {'name': 'Robert Schajer', 'id': '1921191', 'role': 'Visual Effects Producer'}, {'name': 'Viktoria Rucker', 'id': '2092315', 'role': 'Visual Effects Producer'}, {'name': 'Zifeng Zhuo', 'id': '2728022', 'role': 'Visual Effects Producer'}, {'name': 'Andy Walker', 'id': '3129875', 'role': 'Visual Effects Supervisor'}, {'name': 'Björn Mayer', 'id': '1442151', 'role': 'Visual Effects Supervisor'}, {'name': 'Martin Doležal', 'id': '2068365', 'role': 'Visual Effects Supervisor'}, {'name': 'Mitchell S. Drain', 'id': '1377223', 'role': 'Visual Effects Supervisor'}, {'name': 'Sean Pollack', 'id': '1740529', 'role': 'Visual Effects Supervisor'}, {'name': 'Sean Ross', 'id': '6537236', 'role': 'Visual Effects Supervisor'}, {'name': 'Will Towle', 'id': '1855930', 'role': 'Visual Effects Supervisor'}, {'name': 'Yibin AB Su', 'id': '4031953', 'role': 'Visual Effects Supervisor'}, {'name': 'David Coggeshall', 'id': '156947', 'role': 'Writer'}]",
```

# 3. Minimálne 5 párov otázok a odpovedí, aké si predstavujete, že váš systém bude prijímať a čo má odpovedať.

1. What movies did Christopher Nolan direct? - A list of movies directed by Christopher Nolan, with their years, ratings and other available information.

2. Which actors appeared in Inception? - A list of actors who appeared in Inception, potentially including their roles/characters.

3. Find movies released between 2010 and 2015 with an IMDb rating above 8. - A list of movies matching the specified year and rating conditions.

4. Which movies were directed by Steven Spielberg and produced in the USA? - Movies satisfying both the director and country conditions.

5. What movies has Leonardo DiCaprio acted in? - A list of movies associated with Leonardo DiCaprio as an actor.

6. Find science-fiction movies released after 2015. - Movies whose genre includes science fiction and whose release year is greater than 2015.

7. Who directed The Dark Knight? - Christopher Nolan, together with information about the movie and the director.

8. What other movies did the director of Interstellar make? - The system first identifies Christopher Nolan as the director and then returns other movies directed by him.

9. Find movies featuring both Tom Hanks and Meg Ryan. - Movies in which both actors are listed in the cast.

10. What is the Wikipedia description of The Matrix? - The corresponding movie information enriched with the description obtained from Wikipedia.

# 4. Aké frameworky a knižnice ste použili a prečo.

- `playwright` - browser simulation
- `re` - regexs
- `csv`- csv handling
- `requests` - make http requests
- `time` - wait between requests
- `pathlib` - path handling

# 5. Architektúra vášho crawlovacieho systému, vrátane diagramu.

![alt text](image.png)

# 6. Tabuľka s ukážkou vašich metadát, ktoré si ukladáte pri crawlovaní - ak si neukladáte metadáta tak dôvod.

I saved whether the page was visited and saved successfully and I saved the ID of the movie to be able to link it later to the previous information saved

# 7. Odôvodnenie použitých hlavičiek, timeoutov, sleepov

```
TIMEOUT = (5, 30)
SLEEP = 3
HEADERS = {
    "User-Agent": (
        "UniversityProjectMovieCrawler/1.0 "
        "(educational research project; contact: xpoliaki@stuba.sk)"
    ),
    "Accept": "text/html,application/xhtml+xml",
}
```

The crawler uses the following HTTP headers:

- **User-Agent** - identifies the crawler as a university research project and provides contact information. This makes the crawler's identity and purpose transparent to the website operator.

- **Accept: text/html,application/xhtml+xml** - indicates that the crawler accepts HTML and XHTML responses.

Timeouts:

- Connection timeout: **5 seconds** - limits the time spent waiting to establish a connection with the server.

- Read timeout: **30 seconds** - limits the time the crawler waits for incoming data.

These limits prevent the crawler from waiting indefinitely when a connection cannot be established or the server responds slowly.

Sleep interval:

- The crawler uses **SLEEP = 3**, introducing a three-second delay between processing consecutive movies. This helps avoid placing excessive load on the websit's servers. When using **SLEEP = 2** the crawler hit an error of too many requests, so the interval was increased slightly.

# 8. Ukážka vášho reálneho (nie pseudokódu) implementovaného kódu na extrakciu URL z HTML + ideálne aj preklik do reálneho kódu

Extractor 1 - extracts links (IDs) from the main page

```py
import re
import csv
from pathlib import Path

HTML_FILE = "movies.html"
OUTPUT_FILE = "links.csv"

# Read the HTML file
html = Path(HTML_FILE).read_text(encoding="utf-8")

# Extract URLs from href attributes using regex
links = re.findall(r'href="/movie/(\d+).*?"', html)


# Remove duplicates while preserving order
links = list(dict.fromkeys(links))

# Save links to a csv file
with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as csvfile:
    writer = csv.writer(csvfile)

    # Header
    writer.writerow(["movie_id", "is_visited"])

    # One row per movie
    for movie_id in links:
        writer.writerow([movie_id, False])

print(f"Extracted {len(links)} unique movies to {OUTPUT_FILE}")
```

# 9. Ukážka vášho reálneho (nie pseudokódu) implementovaného kódu na extrakciu entít z HTML/text/md + ideálne aj preklik do reálneho kódu

Extractor 2 - extracts most information about each movie

```py
import csv
import re
from pathlib import Path

INPUT_FILE = "links.csv"
OUTPUT_FILE = "movies.csv"
HTML_DIR = Path("html_pages")

fieldnames = [
    "id",
    "title",
    "year",
    "genres",
    "duration_in_minutes",
    "rating",
    "num_of_ratings",
    "description",
    "status",
    "language",
    "budget_usd",
    "revenue_usd",
    "top_crew",
    "top_cast",
]

def main():
    with open(INPUT_FILE, newline="", encoding="utf-8") as csvfile:
        rows = list(csv.DictReader(csvfile))

    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()

        for index, row in enumerate(rows, start=1):
            movie_id = row["movie_id"].strip()

            movie = extract_movie(movie_id)

            writer.writerow(movie)
            print(f"Processed {index}/{len(rows)}: {movie_id}")


def extract_text(pattern, html, index=1, default=""):
    """Return the first captured group, or a default value."""
    match = re.search(pattern, html, re.DOTALL | re.IGNORECASE)
    return match.group(index).strip() if match else default


def extract_movie(movie_id):
    html_file = HTML_DIR / f"{movie_id}.html"

    html = html_file.read_text(encoding="utf-8")

    movie = {
        "id": movie_id,
        "title": "",
        "year": "",
        "genres": "",
        "duration_in_minutes": "",
        "rating": "",
        "num_of_ratings": "",
        "description": "",
        "status": "",
        "language": "",
        "budget_usd": "",
        "revenue_usd": "",
        "top_crew": "",
        "top_cast": "",
    }


    # 1. TITLE
    movie["title"] = extract_text(
        r'<div class="title ott_(true|false)" dir="auto">\s*'
        r'<h2 class="\d+">\s*'
        r'<a href="/movie/[^"]+">\s*(.*?)\s*</a>',
        html,
        index=2
    )
    movie["title"] = movie["title"].replace("&#39;", "'")
    movie["title"] = movie["title"].replace("&amp;", "&")
    movie["title"] = movie["title"].replace("&quot;", "\"")


    # 2. YEAR
    movie["year"] = extract_text(
        r'<div class="title ott_(true|false)" dir="auto">\s*'
        r'<h2 class="\d+">\s*'
        r'<a href="/movie/[^"]+">\s*.*?\s*</a>\s*'
        r'<span class="tag release_date">\((\d{4})\)</span>',
        html,
        index=2
    )


    # 3. GENRES
    genre_tags = extract_text(
        r'<span class="genres">\s*'
        r'(.*?)'
        r'</span>',
        html,
    )

    genre_tags = re.split(r",\sand\s|,\s|\sand\s", genre_tags)

    genres = []

    for genre_tag in genre_tags:
        genres.append(extract_text(r'<a.*?">(.*?)</a>', genre_tag))

    if genres[0] == "":
        movie["genres"] = ""
    else:
        movie["genres"] = genres


    # 4. DURATION
    duration = extract_text(
        r'<span class="runtime">\s*'
        r'(\d*h?\s*\d*m?)\s*'
        r'</span>',
        html,
    )

    hours = re.search(r"(\d+)h", duration)
    minutes = re.search(r"(\d+)m", duration)

    movie["duration_in_minutes"] = ( int(hours.group(1)) * 60 if hours else 0 ) + ( int(minutes.group(1)) if minutes else 0 )
    if movie["duration_in_minutes"] == 0:
        movie["duration_in_minutes"] = ""


    # 5. RAITING
    movie["rating"] = extract_text(
        r'<div class="user_score_chart" data-percent="(\d*)"',
        html,
    )


    # 6. NUM OF RAITINGS
    movie["num_of_ratings"] = extract_text(
        r'"ratingCount":(\d*),',
        html,
    )

    if movie["num_of_ratings"] == "" and movie["rating"] == "0":
        movie["rating"] = ""


    # 7. DESCRIPTION
    movie["description"] = extract_text(
        r'<div class="overview" dir="auto">\s*'
        r'<p>(.*?)</p>\s*'
        r'</div>',
        html,
    )
    if "We don't have an overview translated in English. Help us expand our database by adding one." in movie["description"]:
        movie["description"] = ""


    # 8. STATUS
    movie["status"] = extract_text(
        r'<p>\s*'
        r'<strong><bdi>Status</bdi></strong> (.*?)\s*'
        r'</p>',
        html,
    )


    # 9. LANGUAGE
    movie["language"] = extract_text(
        r'<p>\s*'
        r'<strong><bdi>Original Language</bdi></strong> (.*?)\s*'
        r'</p>',
        html,
    )


    # 10. BUDGET USD
    movie["budget_usd"] = extract_text(
        r'<p>\s*'
        r'<strong><bdi>Budget</bdi></strong> \$(.*?)\s*'
        r'</p>',
        html,
    )


    # 11. REVENUE USD
    movie["revenue_usd"] = extract_text(
        r'<p>\s*'
        r'<strong><bdi>Revenue</bdi></strong> \$(.*?)\s*'
        r'</p>',
        html,
    )


    # 12. TOP CREW
    crew_tags = extract_text(
        r'<ol class="people no_image">\s*'
        r'(.*?)'
        r'</ol>',
        html,
    )

    crew_tags = re.split(r'</li>\s*<li class="profile">', crew_tags)

    crew = []

    for crew_tag in crew_tags:
        name = extract_text(
            r'<p>\s*'
            r'<a href=".*?">\s*'
            r'(.*?)'
            r'</a>\s*'
            r'</p>',
            crew_tag
        )

        id = extract_text(
            r'<p>\s*'
            r'<a href="/person/(\d*).*?">\s*'
            r'.*?'
            r'</a>\s*'
            r'</p>',
            crew_tag
        )

        role = extract_text(
            r'<p class="character">'
            r'(.*?)'
            r'</p>',
            crew_tag
        )

        crew.append({
            "name": name,
            "id": id,
            "role": role
        })

    if crew[0]["name"] == "" and crew[0]["id"] == "" and crew[0]["role"] == "":
        movie["top_crew"] = ""
    else:
        movie["top_crew"] = crew


    # 13. TOP CAST
    cast_tags = extract_text(
        r'<ol class="people scroller">\s*'
        r'(.*?)'
        r'</ol>',
        html,
    )

    cast_tags = re.split(r'</li>\s*<li class="card">', cast_tags)

    cast = []

    for cast_tag in cast_tags:
        name = extract_text(
            r'<p>\s*'
            r'<a href=".*?">\s*'
            r'(.*?)'
            r'</a>\s*'
            r'</p>',
            cast_tag
        )

        id = extract_text(
            r'<p>\s*'
            r'<a href="/person/(\d*).*?">\s*'
            r'.*?'
            r'</a>\s*'
            r'</p>',
            cast_tag
        )

        role = extract_text(
            r'<p class="character">'
            r'(.*?)'
            r'</p>',
            cast_tag
        )

        cast.append({
            "name": name,
            "id": id,
            "role": role
        })

    if cast[0]["name"] == "" and cast[0]["id"] == "" and cast[0]["role"] == "":
        movie["top_cast"] = ""
    else:
        movie["top_cast"] = cast

    return movie



if __name__ == "__main__":
    main()
```

Extractor 3 - extracts information about people involved into movie porduction

```py
import csv
import re
from pathlib import Path

INPUT_FILE = "movies_in.csv"
OUTPUT_FILE = "movies_out.csv"
HTML_DIR = Path("html_pages_crew")

fieldnames = [
    "id",
    "title",
    "year",
    "genres",
    "duration_in_minutes",
    "rating",
    "num_of_ratings",
    "description",
    "status",
    "language",
    "budget_usd",
    "revenue_usd",
    "top_crew",
    "top_cast",
    "all_crew",
    "all_cast"
]

def main():
    with open(INPUT_FILE, newline="", encoding="utf-8") as csvfile:
        rows = list(csv.DictReader(csvfile))

    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()

        for index, row in enumerate(rows, start=1):
            movie_id = row["id"]
            title = row["title"]
            year = row["year"]
            genres = row["genres"]
            duration_in_minutes = row["duration_in_minutes"]
            rating = row["rating"]
            num_of_ratings = row["num_of_ratings"]
            description = row["description"]
            status = row["status"]
            language = row["language"]
            budget_usd = row["budget_usd"]
            revenue_usd = row["revenue_usd"]
            top_crew = row["top_crew"]
            top_cast = row["top_cast"]

            movie = extract_movie(
                movie_id,
                title,
                year,
                genres,
                duration_in_minutes,
                rating,
                num_of_ratings,
                description,
                status,
                language,
                budget_usd,
                revenue_usd,
                top_crew,
                top_cast
            )

            writer.writerow(movie)
            print(f"Processed {index}/{len(rows)}: {movie_id}")


def extract_text(pattern, html, index=1, default=""):
    """Return the first captured group, or a default value."""
    match = re.search(pattern, html, re.DOTALL | re.IGNORECASE)
    return match.group(index).strip() if match else default


def extract_movie(
        movie_id,
        title,
        year,
        genres,
        duration_in_minutes,
        rating,
        num_of_ratings,
        description,
        status,
        language,
        budget_usd,
        revenue_usd,
        top_crew,
        top_cast
    ):

    html_file = HTML_DIR / f"{movie_id}_crew.html"

    html = html_file.read_text(encoding="utf-8")

    movie = {
        "id": movie_id,
        "title": title,
        "year": year,
        "genres": genres,
        "duration_in_minutes": duration_in_minutes,
        "rating": rating,
        "num_of_ratings": num_of_ratings,
        "description": description,
        "status": status,
        "language": language,
        "budget_usd": budget_usd,
        "revenue_usd": revenue_usd,
        "top_crew": top_crew,
        "top_cast": top_cast,
        "all_crew": "",
        "all_cast": ""
    }


    # 14. ALL CREW
    crew_tags = extract_text(
        r'<section class="panel pad">\s*'
        r'<h3>Crew <span>\d+</span></h3>\s*'
        r'(.*?)'
        r'</section>',
        html,
    )

    crew_tags = re.split(r'</li>\s*<li>', crew_tags)

    crew = []

    for crew_tag in crew_tags:
        name = extract_text(
            r'<p>\s*'
            r'<a href=".*?">\s*'
            r'(.*?)'
            r'</a>\s*'
            r'</p>',
            crew_tag
        )

        id = extract_text(
            r'<p>\s*'
            r'<a href="/person/(\d*).*?">\s*'
            r'.*?'
            r'</a>\s*'
            r'</p>',
            crew_tag
        )

        role = extract_text(
            r'<p class="episode_count_crew">'
            r'(.*?)'
            r'</p>',
            crew_tag
        )

        crew.append({
            "name": name,
            "id": id,
            "role": role
        })

    if crew[0]["name"] == "" and crew[0]["id"] == "" and crew[0]["role"] == "":
        movie["all_crew"] = ""
    else:
        movie["all_crew"] = crew


    # 15. ALL CAST
    cast_tags = extract_text(
        r'<section class="panel pad">\s*'
        r'<h3>Cast <span>\d+</span></h3>\s*'
        r'(.*?)'
        r'</section>',
        html,
    )

    cast_tags = re.split(r'</li>\s*<li', cast_tags)

    cast = []

    for cast_tag in cast_tags:
        name = extract_text(
            r'<p>\s*'
            r'<a href=".*?">\s*'
            r'(.*?)'
            r'</a>\s*'
            r'</p>',
            cast_tag
        )

        id = extract_text(
            r'<p>\s*'
            r'<a href="/person/(\d*).*?">\s*'
            r'.*?'
            r'</a>\s*'
            r'</p>',
            cast_tag
        )

        role = extract_text(
            r'<p class="character">'
            r'(.*?)'
            r'</p>',
            cast_tag
        )

        cast.append({
            "name": name,
            "id": id,
            "role": role
        })

    if cast[0]["name"] == "" and cast[0]["id"] == "" and cast[0]["role"] == "":
        movie["all_cast"] = ""
    else:
        movie["all_cast"] = cast

    return movie


if __name__ == "__main__":
    main()
```

# 10. Opis vami vytvoreného indexera a INDEXU (TF), koľko krát ho vytvárate etc.

The indexer creates an inverted index from the movie metadata. It tokenizes text from selected fields, including titles, descriptions, genres, actors, and crew members, and calculates each term's frequency (TF) within each movie.

The index maps each term to the movie documents in which it appears and its frequency in each document. It also stores document frequencies and document lengths. The index is saved to `inverted_index.json` for reuse.

# 11. Opis vami implementovaných metód výpočtu “idf”

1. Standard IDF

```py
df = document_frequencies.get(term, 0) # number of documents contaning the term

if df == 0:
    return 0.0

return math.log(total_documents / df)
```

This method assigns higher weights to terms appearing in fewer documents and a weight of zero to terms present in every document.

2. Smoothed IDF

```py
df = document_frequencies.get(term, 0) # number of documents contaning the term

return math.log( (total_documents + 1) / (df + 1) ) + 1
```

This method applies smoothing by adding one to the total number of documents and the document frequency, then adds a constant of one to the result. Unlike standard IDF, it assigns a positive weight even to terms appearing in every document and handles terms absent from the collection without a division-by-zero error.

# 12. Ukážka porovnania správania jednotlivých metód výpočtu “idf” na aspoň 3 vstupných dopytoch (queries)

```text
Search movies (or type 'exit'): spider man

┏━┓╺┳╸┏━┓┏┓╻╺┳┓┏━┓┏━┓╺┳┓   ╻╺┳┓┏━╸
┗━┓ ┃ ┣━┫┃┗┫ ┃┃┣━┫┣┳┛ ┃┃   ┃ ┃┃┣╸
┗━┛ ╹ ╹ ╹╹ ╹╺┻┛╹ ╹╹┗╸╺┻┛   ╹╺┻┛╹

01. Spider-Man: Across the Spider-Verse (2023) - score: 20.5185
02. Beverly Hills Cop III (1994) - score: 18.1464
03. Spider-Man 2 (2004) - score: 17.4507
04. Spider-Man: Into the Spider-Verse (2018) - score: 16.5979
05. Spider-Man: No Way Home (2021) - score: 16.0530
06. Spider-Man: Homecoming (2017) - score: 15.3188
07. Spider-Man (2002) - score: 15.1901
08. Spider-Man 3 (2007) - score: 15.0415
09. Spider-Man: Brand New Day (2026) - score: 14.6506
10. Charlotte's Web (2006) - score: 14.1773

┏━┓┏┳┓┏━┓┏━┓╺┳╸╻ ╻┏━╸╺┳┓   ╻╺┳┓┏━╸
┗━┓┃┃┃┃ ┃┃ ┃ ┃ ┣━┫┣╸  ┃┃   ┃ ┃┃┣╸
┗━┛╹ ╹┗━┛┗━┛ ╹ ╹ ╹┗━╸╺┻┛   ╹╺┻┛╹

01. Spider-Man: Across the Spider-Verse (2023) - score: 27.2640
02. Beverly Hills Cop III (1994) - score: 24.0210
03. Spider-Man 2 (2004) - score: 24.0021
04. Spider-Man: No Way Home (2021) - score: 21.7589
05. Spider-Man: Into the Spider-Verse (2018) - score: 21.7411
06. Spider-Man: Homecoming (2017) - score: 20.9779
07. Spider-Man (2002) - score: 20.7157
08. Spider-Man 3 (2007) - score: 20.4130
09. Spider-Man: Brand New Day (2026) - score: 19.6168
10. Spider-Man (1977) - score: 19.1362
```

```text
Search movies (or type 'exit'): hayao miyazaki

┏━┓╺┳╸┏━┓┏┓╻╺┳┓┏━┓┏━┓╺┳┓   ╻╺┳┓┏━╸
┗━┓ ┃ ┣━┫┃┗┫ ┃┃┣━┫┣┳┛ ┃┃   ┃ ┃┃┣╸
┗━┛ ╹ ╹ ╹╹ ╹╺┻┛╹ ╹╹┗╸╺┻┛   ╹╺┻┛╹

01. Howl's Moving Castle (2004) - score: 26.5248
02. Kiki's Delivery Service (1989) - score: 26.5248
03. The Castle of Cagliostro (1979) - score: 26.5248
04. The Boy and the Heron (2023) - score: 24.7895
05. Warriors of the Wind (1984) - score: 23.3271
06. Arrietty (2010) - score: 23.3271
07. Whisper of the Heart (1995) - score: 23.3271
08. From Up on Poppy Hill (2011) - score: 22.3436
09. Spirited Away (2001) - score: 20.8812
10. The Cat Returns (2002) - score: 20.8812

┏━┓┏┳┓┏━┓┏━┓╺┳╸╻ ╻┏━╸╺┳┓   ╻╺┳┓┏━╸
┗━┓┃┃┃┃ ┃┃ ┃ ┃ ┣━┫┣╸  ┃┃   ┃ ┃┃┣╸
┗━┛╹ ╹┗━┛┗━┛ ╹ ╹ ╹┗━╸╺┻┛   ╹╺┻┛╹

01. Howl's Moving Castle (2004) - score: 31.1623
02. Kiki's Delivery Service (1989) - score: 31.1623
03. The Castle of Cagliostro (1979) - score: 31.1623
04. The Boy and the Heron (2023) - score: 29.1510
05. Warriors of the Wind (1984) - score: 27.4055
06. Arrietty (2010) - score: 27.4055
07. Whisper of the Heart (1995) - score: 27.4055
08. From Up on Poppy Hill (2011) - score: 26.3161
09. Spirited Away (2001) - score: 24.5707
10. The Cat Returns (2002) - score: 24.5707
```

```text
Search movies (or type 'exit'): wes anderson

┏━┓╺┳╸┏━┓┏┓╻╺┳┓┏━┓┏━┓╺┳┓   ╻╺┳┓┏━╸
┗━┓ ┃ ┣━┫┃┗┫ ┃┃┣━┫┣┳┛ ┃┃   ┃ ┃┃┣╸
┗━┛ ╹ ╹ ╹╹ ╹╺┻┛╹ ╹╹┗╸╺┻┛   ╹╺┻┛╹

01. Fantastic Mr. Fox (2009) - score: 14.0480
02. The Royal Tenenbaums (2001) - score: 12.6983
03. The Grand Budapest Hotel (2014) - score: 12.3067
04. The Darjeeling Limited (2007) - score: 12.3067
05. Rushmore (1998) - score: 11.7196
06. Moonrise Kingdom (2012) - score: 11.3279
07. The Life Aquatic with Steve Zissou (2004) - score: 11.3279
08. The Phoenician Scheme (2025) - score: 10.8230
09. Asteroid City (2023) - score: 10.8230
10. The French Dispatch of the Liberty, Kansas Evening Sun (2021) - score: 10.8230

┏━┓┏┳┓┏━┓┏━┓╺┳╸╻ ╻┏━╸╺┳┓   ╻╺┳┓┏━╸
┗━┓┃┃┃┃ ┃┃ ┃ ┃ ┣━┫┣╸  ┃┃   ┃ ┃┃┣╸
┗━┛╹ ╹┗━┛┗━┛ ╹ ╹ ╹┗━╸╺┻┛   ╹╺┻┛╹

01. Fantastic Mr. Fox (2009) - score: 19.5944
02. The Royal Tenenbaums (2001) - score: 17.6859
03. The Grand Budapest Hotel (2014) - score: 17.0712
04. The Darjeeling Limited (2007) - score: 17.0712
05. Rushmore (1998) - score: 16.4203
06. Moonrise Kingdom (2012) - score: 15.8056
07. The Life Aquatic with Steve Zissou (2004) - score: 15.8056
08. The Phoenician Scheme (2025) - score: 15.0132
09. Asteroid City (2023) - score: 15.0132
10. The French Dispatch of the Liberty, Kansas Evening Sun (2021) - score: 15.0132
```

# 13. Tabuľka so štatistikou vami vycrawlovaných dokumentov - počet, veľkosť na disku, koľko z nich je relevantných pre váš projekt.

| page type        | count  | space on disk |
| ---------------- | ------ | ------------- |
| home page        | 1      | 17.7 MB       |
| movie pages      | 10 000 | 1.46 GB       |
| crew/cast pages  | 10 000 | 1.64 GB       |
| wiki movie pages | 9 202  | 2.51 GB       |
