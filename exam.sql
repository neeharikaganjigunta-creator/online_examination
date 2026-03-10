-- MySQL dump 10.13  Distrib 8.0.31, for Win64 (x86_64)
--
-- Host: localhost    Database: exam
-- ------------------------------------------------------
-- Server version	8.0.31

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!50503 SET NAMES utf8mb4 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

--
-- Table structure for table `admin`
--

DROP TABLE IF EXISTS `admin`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `admin` (
  `firstname` varchar(100) DEFAULT NULL,
  `lastname` varchar(100) DEFAULT NULL,
  `mobilenumber` bigint DEFAULT NULL,
  `emailaddress` varchar(150) DEFAULT NULL,
  `username` varchar(100) NOT NULL,
  `password` varchar(150) DEFAULT NULL,
  PRIMARY KEY (`username`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `admin`
--

LOCK TABLES `admin` WRITE;
/*!40000 ALTER TABLE `admin` DISABLE KEYS */;
INSERT INTO `admin` VALUES ('ankitha','chedella',1122324244,'cgvc@gmail.com','ankitha03','Ankitha@2003');
/*!40000 ALTER TABLE `admin` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `courses`
--

DROP TABLE IF EXISTS `courses`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `courses` (
  `course_id` varchar(100) NOT NULL,
  `course_name` varchar(100) DEFAULT NULL,
  `duration` time DEFAULT NULL,
  PRIMARY KEY (`course_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `courses`
--

LOCK TABLES `courses` WRITE;
/*!40000 ALTER TABLE `courses` DISABLE KEYS */;
INSERT INTO `courses` VALUES ('ht01','html','00:10:00'),('pho1','physics','00:10:00'),('py01','python','00:10:00');
/*!40000 ALTER TABLE `courses` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `questions`
--

DROP TABLE IF EXISTS `questions`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `questions` (
  `question_id` varchar(100) NOT NULL,
  `question` varchar(500) DEFAULT NULL,
  `course_id` varchar(100) DEFAULT NULL,
  `option1` varchar(100) DEFAULT NULL,
  `option2` varchar(100) DEFAULT NULL,
  `option3` varchar(100) DEFAULT NULL,
  `option4` varchar(100) DEFAULT NULL,
  `correctoption` varchar(100) DEFAULT NULL,
  `marks` int DEFAULT NULL,
  PRIMARY KEY (`question_id`),
  KEY `course_id` (`course_id`),
  CONSTRAINT `questions_ibfk_1` FOREIGN KEY (`course_id`) REFERENCES `courses` (`course_id`) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `questions`
--

LOCK TABLES `questions` WRITE;
/*!40000 ALTER TABLE `questions` DISABLE KEYS */;
INSERT INTO `questions` VALUES ('pq01','what is meant by thermo in thermodynamics?','pho1','heat','cold','temparature','energy','heat',3),('pq02','which of the following is not a non-contact force?','pho1','gravitational force','frictional force','magnetic force','electrostatic force','frictional force',4),('pq03','which of the following forces operates among charged particles?','pho1','gravitational force','electromagnetic force','Strong nuclear force','weak nuclear force','electromagnetic force',5),('pyq01','Who developed Python Programming Language?     ','py01','Wick van Rossum',' Rasmus Lerdorf','Guido van Rossum ','Niene Stom','Guido van Rossum ',5),('pyq02','Which of the following concepts is not a part of Python?','py01','pointers','loops','Dynamic Typing','All of the above','pointers',4);
/*!40000 ALTER TABLE `questions` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `student`
--

DROP TABLE IF EXISTS `student`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `student` (
  `firstname` varchar(100) DEFAULT NULL,
  `lastname` varchar(100) DEFAULT NULL,
  `contactnumber` bigint DEFAULT NULL,
  `emailaddress` varchar(150) DEFAULT NULL,
  `studentid` int NOT NULL,
  `username` varchar(100) DEFAULT NULL,
  `password` varchar(150) DEFAULT NULL,
  PRIMARY KEY (`studentid`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `student`
--

LOCK TABLES `student` WRITE;
/*!40000 ALTER TABLE `student` DISABLE KEYS */;
INSERT INTO `student` VALUES ('nwdndc','mdjcn',6273883,'jdcj@gmail.com',63,'wndcendn','7837273'),('aam1','chedella',1122324244,'asjhjs@kahkss',123,'ajdks','twtw'),('nwdndc','mdjcn',6273883,'jdcj@gmail.com',633,'wndcendn','78'),('ankitha1','chedella',1122324244,'asjhjs@kahkss',1234,'ankitha03','3'),('w221','12121',7236782627,'ghbvkhb@hgbk.com',2121,'2121','211'),('john','smith',1234567890,'john@smith.com',12345,'john_123','e3e'),('hggh','iijk',358856445,'cgvc@gmail.com',34560,'tyughh','89098'),('hggh1','iijk',358856445,'cgvc@gmail.com',34561,'tyughh','89098'),('hggh','iijk',358856445,'cgvc@gmail.com',34567,'tyughh','89098'),('vhjsd1','kfhkfjf',7236782627,'fgjqefjqjf@gmail.com',46716,'dgfvhegfh','fbfkjekefk'),('ankitha','dbsd',3225257934,'sgwg@hekwen.com',123335,'bssjb','bfjbwj'),('lam','kar',1122324,'asjhjs@kahkss',123456,'ajdksf','sdfsgdg'),('vhjsd1','kfhkfjf',7236782627,'fgjqefjqjf@gmail.com',467164,'dgfvhegfh','fbfkjekefk'),('djbjdb1','bqbdq1',4457295223,'hdhjdg@gmail.com',547326,'fbhkfbh','bvfeh'),('hello','world',9177806313,'udhj@bgh.com',763582,'eswae','ffjdb'),('djbjdb1','bqbdq1',4457295223,'hdhjdg@gmail.com',5473267,'fbhkfbh','bvfeh');
/*!40000 ALTER TABLE `student` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `submit`
--

DROP TABLE IF EXISTS `submit`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `submit` (
  `optionselected` varchar(150) DEFAULT NULL,
  `studentid` int DEFAULT NULL,
  `course_id` varchar(100) DEFAULT NULL,
  `question_id` varchar(100) DEFAULT NULL,
  KEY `studentid` (`studentid`),
  KEY `course_id` (`course_id`),
  KEY `question_id` (`question_id`),
  CONSTRAINT `submit_ibfk_1` FOREIGN KEY (`studentid`) REFERENCES `student` (`studentid`),
  CONSTRAINT `submit_ibfk_2` FOREIGN KEY (`course_id`) REFERENCES `courses` (`course_id`),
  CONSTRAINT `submit_ibfk_3` FOREIGN KEY (`question_id`) REFERENCES `questions` (`question_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `submit`
--

LOCK TABLES `submit` WRITE;
/*!40000 ALTER TABLE `submit` DISABLE KEYS */;
INSERT INTO `submit` VALUES ('heat',12345,'pho1','pq01'),('gravitational force',12345,'pho1','pq02'),('electromagnetic force',12345,'pho1','pq03'),('heat',1234,'pho1','pq01'),('frictional force',1234,'pho1','pq02'),('gravitational force',1234,'pho1','pq03'),('Guido van Rossum ',12345,'py01','pyq01'),('pointers',12345,'py01','pyq02');
/*!40000 ALTER TABLE `submit` ENABLE KEYS */;
UNLOCK TABLES;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2023-01-25 16:03:03


-- CREATE payment (sno,stid,money,date)