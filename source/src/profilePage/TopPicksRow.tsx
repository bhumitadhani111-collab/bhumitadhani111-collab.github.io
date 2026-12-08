// TopPicksRow.tsx
import React, { useRef } from 'react';
import { useNavigate } from 'react-router-dom';
import { motion } from 'framer-motion';
import './TopPicksRow.css';
import './posterCards.css';
import { FaCode, FaBriefcase, FaProjectDiagram, FaEnvelope, FaGithub } from 'react-icons/fa';
import { ProfileType } from '../types';
import { staggerContainer, fadeSlideUp, cardHover } from '../motion';

interface TopPicksRowProps {
  profile: ProfileType;
}

const SKILLS = { title: "Skills", sub: "AI · Search · Analytics", imgSrc: "/cards/skills.jpg", icon: <FaCode />, route: "/skills" };
const PROJECTS = { title: "Case Studies", sub: "Adobe · Flipkart · Cloudsphere", imgSrc: "/cards/projects.jpg", icon: <FaProjectDiagram />, route: "/projects" };
const EXPERIENCE = { title: "Experience", sub: "5+ years in product", imgSrc: "/cards/experience.jpg", icon: <FaBriefcase />, route: "/work-experience" };
const GITHUB = { title: "GitHub Projects", sub: "10 open-source tools", imgSrc: "/cards/github.jpg", icon: <FaGithub />, route: "/github-projects" };
const CONTACT = { title: "Contact Me", sub: "Let's talk product", imgSrc: "/cards/contact.jpg", icon: <FaEnvelope />, route: "/contact-me" };

const topPicksConfig: Record<ProfileType, { title: string; sub: string; imgSrc: string; icon: JSX.Element; route: string }[]> = {
  Recruiter: [GITHUB, EXPERIENCE, SKILLS, PROJECTS, CONTACT],
  'Hiring Manager': [GITHUB, PROJECTS, EXPERIENCE, SKILLS, CONTACT],
  Engineer: [GITHUB, PROJECTS, SKILLS, EXPERIENCE, CONTACT],
  Stalker: [GITHUB, CONTACT, EXPERIENCE, PROJECTS, SKILLS],
};

const TopPicksRow: React.FC<TopPicksRowProps> = ({ profile }) => {
  const navigate = useNavigate();
  const topPicks = topPicksConfig[profile];
  const constraintsRef = useRef<HTMLDivElement>(null);

  return (
    <div className="top-picks-row">
      <h2 className="row-title">Today's Top Picks for {profile}</h2>
      <div className="card-row-viewport" ref={constraintsRef}>
        <motion.div
          className="card-row"
          variants={staggerContainer(0.08)}
          initial="hidden"
          animate="visible"
        >
          {topPicks.map((pick, index) => (
            <motion.div
              key={index}
              className="pick-card"
              variants={fadeSlideUp}
              onClick={() => navigate(pick.route)}
              {...cardHover}
            >
              <img src={pick.imgSrc} alt={pick.title} className="pick-image" draggable={false} />
              <div className="overlay">
                <div className="pick-label">{pick.title}<span className="pick-sub">{pick.sub}</span></div>
              </div>
            </motion.div>
          ))}
        </motion.div>
      </div>
    </div>
  );
};

export default TopPicksRow;
