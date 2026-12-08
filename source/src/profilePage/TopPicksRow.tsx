// TopPicksRow.tsx
import React, { useRef } from 'react';
import { useNavigate } from 'react-router-dom';
import { motion } from 'framer-motion';
import './TopPicksRow.css';
import { FaCode, FaBriefcase, FaProjectDiagram, FaEnvelope, FaGithub } from 'react-icons/fa';
import { ProfileType } from '../types';
import { staggerContainer, fadeSlideUp, cardHover } from '../motion';

interface TopPicksRowProps {
  profile: ProfileType;
}

const SKILLS = { title: "Skills", imgSrc: "/cards/skills.jpg", icon: <FaCode />, route: "/skills" };
const PROJECTS = { title: "Case Studies", imgSrc: "/cards/projects.jpg", icon: <FaProjectDiagram />, route: "/projects" };
const EXPERIENCE = { title: "Experience", imgSrc: "/cards/experience.jpg", icon: <FaBriefcase />, route: "/work-experience" };
const GITHUB = { title: "GitHub Projects", imgSrc: "/cards/github.jpg", icon: <FaGithub />, route: "/github-projects" };
const CONTACT = { title: "Contact Me", imgSrc: "/cards/contact.jpg", icon: <FaEnvelope />, route: "/contact-me" };

const topPicksConfig: Record<ProfileType, { title: string; imgSrc: string; icon: JSX.Element; route: string }[]> = {
  Recruiter: [EXPERIENCE, SKILLS, PROJECTS, GITHUB, CONTACT],
  'Hiring Manager': [PROJECTS, EXPERIENCE, GITHUB, SKILLS, CONTACT],
  Engineer: [GITHUB, PROJECTS, SKILLS, EXPERIENCE, CONTACT],
  Stalker: [CONTACT, GITHUB, EXPERIENCE, PROJECTS, SKILLS],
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
                <div className="pick-label">{pick.title}</div>
              </div>
            </motion.div>
          ))}
        </motion.div>
      </div>
    </div>
  );
};

export default TopPicksRow;
