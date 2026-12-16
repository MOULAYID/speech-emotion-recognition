-- phpMyAdmin SQL Dump
-- version 4.6.6deb5
-- https://www.phpmyadmin.net/
--
-- Host: localhost:3306
-- Generation Time: Mar 30, 2019 at 06:45 PM
-- Server version: 5.7.25-0ubuntu0.18.04.2
-- PHP Version: 7.2.15-0ubuntu0.18.04.2

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `memo`
--

-- --------------------------------------------------------

--
-- Table structure for table `movies`
--

CREATE TABLE `movies` (
  `id` int(25) NOT NULL,
  `title` varchar(200) NOT NULL,
  `year` int(4) NOT NULL,
  `rate` int(2) NOT NULL,
  `poster` varchar(250) NOT NULL,
  `poster_big` varchar(250) NOT NULL,
  `description` varchar(500) NOT NULL,
  `quality` varchar(5) NOT NULL,
  `ranke` varchar(30) NOT NULL,
  `type` varchar(25) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8;

--
-- Dumping data for table `movies`
--

INSERT INTO `movies` (`id`, `title`, `year`, `rate`, `poster`, `poster_big`, `description`, `quality`, `ranke`, `type`) VALUES
(1, 'Game of thrones', 2011, 10, './img/pos/got.jpg', './img/poster/got.jpg', 'George R.R. Martin\'s best-selling book series \"A Song of Ice and Fire\" is brought to the screen as HBO sinks its considerable storytelling teeth into the medieval fantasy epic. It\'s the depiction of two powerful families -- kings and queens, knights and renegades, liars and honest men -- playing a d…', 'FHD', '+60', 'Fantasia, Drama'),
(2, 'Gotham', 2014, 8, './img/pos/gotham.jpg', './img/poster/gotham.jpg', 'James Gordon is a rising detective in the dangerously corrupt Gotham City, where his late father was a successful district attorney. Brave, honest and determined to prove himself, Gordon must navigate the dirty politics of Gotham\'s justice system as well as the rise of malevolent villains, including…', 'HD', '+16', 'Drama, Crime'),
(3, 'Captain marvel', 2019, 7, './img/pos/cm.jpg', './img/poster/cm.jpg', 'Captain Marvel is an extraterrestrial Kree warrior who finds herself caught in the middle of an intergalactic battle between her people and the Skrulls. Living on Earth in 1995, she keeps having recurring memories of another life as U.S. Air Force pilot Carol Danvers. With help from Nick Fury, Capta…', 'HDCam', '+2', 'waste-of-time'),
(4, 'Lucifer', 2016, 8, './img/pos/lucifer.jpg', './img/poster/lucifer.jpg', 'Based on characters created by Neil Gaiman, Sam Kieth and Mike Dringenberg, this series follows Lucifer, the original fallen angel, who has become dissatisfied with his life in hell. After abandoning his throne and retiring to Los Angeles, Lucifer indulges in his favorite things (women, wine and son… ', '4K', '+16', 'Comedy, Crime'),
(5, 'Narcos', 2015, 9, './img/pos/narcos.jpg', './img/poster/narcos.jpg', 'Netflix chronicles the rise of the cocaine trade in Colombia and the gripping real-life stories of drug kingpins of the late \'80s in this raw, gritty original series. Also detailed are the actions taken by law enforcement as they battle in the war on drugs, targeting notorious and powerful figures t… ', 'HD+', '+16', 'Crime, Drama'),
(6, 'Stranger things', 2016, 9, './img/pos/st.jpg', './img/poster/st.jpg', 'It\'s the fall of 1984, about a year after Will Byers was found, and he has been plagued by seeing visions of the Upside Down featuring a more dangerous monster. That leads the boy to see a suspiciously friendly new doctor, with the possibility that Will\'s visions are the result of suffering from PTS…', '4K', '+9', 'Fantasia, Drama'),
(7, 'Aladdin', 2019, 6, './img/pos/aladdin.jpg', './img/poster/aladdin.jpg', 'Young Aladdin embarks on a magical adventure after finding a lamp that releases a wisecracking genie.\r\n', 'HD', 'F', 'Comedy'),
(8, 'IT', 2017, 7, './img/pos/it.jpg', './img/poster/it.png', 'Seven young outcasts in Derry, Maine, are about to face their worst nightmare -- an ancient, shape-shifting evil that emerges from the sewer every 27 years to prey on the town\'s children. Banding together over the course of one horrifying summer, the friends must overcome their own personal fears to…', 'HD+', '+13', 'Drama, Mystery'),
(9, 'IO', 2019, 5, './img/pos/io.jpg', './img/poster/io.jpg', 'In a post-apocalyptic time, the earth has been rendered toxic, and most of humanity has abandoned the planet and colonised one of Jupiter\'s moons, IO. But young scientist Sam Walden has stayed behind and dedicated herself to finding a way for human beings to survive on Earth. After sending out a rad…', '4K', '+13', 'Sci-fi'),
(10, 'Hobbs and Shaw', 2019, 8, './img/pos/hs.jpg', './img/poster/hs.jpg', 'Ever since hulking lawman Hobbs (Johnson), a loyal agent of America\'s Diplomatic Security Service, and lawless outcast Shaw (Statham), a former British military elite operative, first faced off in 2015’s Furious 7, the duo have swapped smack talk and body blows as they’ve tried to take each other do…', 'HD+', '+13', 'Mystery, Action'),
(11, 'Avengers: Endgame', 2019, 8, './img/pos/avengers.jpg', './img/poster/avengers.jpg', 'Adrift in space with no food or water, Tony Stark sends a message to Pepper Potts as his oxygen supply starts to dwindle. Meanwhile, the remaining Avengers -- Thor, Black Widow, Captain America and Bruce Banner -- must figure out a way to bring back their vanquished allies for an epic showdown with …', '4K', '+13', 'Fantasy, Science'),
(12, 'spiderman', 2019, 10, './img/pos/sm.jpg', './img/poster/sm.jpg', 'Peter Parker\'s relaxing European vacation takes an unexpected turn when Nick Fury suddenly shows up in his hotel room. Parker soon finds himself donning the Spider-Man suit to help Fury stop the evil Mysterio from wreaking havoc across the continent.', '4K', 'F', 'Fantasy, Sci-fi');

--
-- Indexes for dumped tables
--

--
-- Indexes for table `movies`
--
ALTER TABLE `movies`
  ADD PRIMARY KEY (`id`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `movies`
--
ALTER TABLE `movies`
  MODIFY `id` int(25) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=13;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
