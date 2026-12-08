import React, {useEffect} from 'react';
import { motion } from 'framer-motion';
import './Skills.css';
import { skillsData } from '../data/constants';

import {
  FaRoute, FaUsers, FaProjectDiagram, FaHandshake, FaRobot, FaSearch, FaClipboardCheck,
  FaBrain, FaShieldAlt, FaUserLock, FaSortAmountDown, FaMagic, FaChartLine, FaPython,
  FaDatabase, FaMicrosoft, FaAws, FaServer, FaFlask, FaFilter, FaBullseye, FaShoppingCart,
  FaCloud, FaStar,
} from 'react-icons/fa';
import { staggerContainer, fadeSlideUp, cardHover } from '../motion';

const iconMap: { [key: string]: JSX.Element } = {
  FaRoute: <FaRoute />, FaUsers: <FaUsers />, FaProjectDiagram: <FaProjectDiagram />,
  FaHandshake: <FaHandshake />, FaRobot: <FaRobot />, FaSearch: <FaSearch />,
  FaClipboardCheck: <FaClipboardCheck />, FaBrain: <FaBrain />, FaShieldAlt: <FaShieldAlt />,
  FaUserLock: <FaUserLock />, FaSortAmountDown: <FaSortAmountDown />, FaMagic: <FaMagic />,
  FaChartLine: <FaChartLine />, FaPython: <FaPython />, FaDatabase: <FaDatabase />,
  FaMicrosoft: <FaMicrosoft />, FaAws: <FaAws />, FaServer: <FaServer />, FaFlask: <FaFlask />,
  FaFilter: <FaFilter />, FaBullseye: <FaBullseye />, FaShoppingCart: <FaShoppingCart />,
  FaCloud: <FaCloud />,
};

const Skills: React.FC = () => {
  // Add this block to force the page to scroll to the top on load!
  useEffect(() => {
    window.scrollTo(0, 0);
  }, []);

  // Group skills by category
  const skillsByCategory = skillsData.reduce((acc: any, skill: any) => {
    if (!acc[skill.category]) acc[skill.category] = [];
    acc[skill.category].push(skill);
    return acc;
  }, {});

  return (
    <div className="skills-container" id="skills">
      {Object.keys(skillsByCategory).map((category, index) => (
        <div key={index} className="skill-category">
          <motion.h3
            className="category-title"
            initial={{ opacity: 0, y: 20 }}
            whileInView={{ opacity: 1, y: 0 }}
            viewport={{ once: true, amount: 0.4 }}
            transition={{ duration: 0.5 }}
          >
            {category}
          </motion.h3>
          <motion.div
            className="skills-grid"
            variants={staggerContainer(0.06)}
            initial="hidden"
            whileInView="visible"
            viewport={{ once: true, amount: 0.2 }}
          >
            {skillsByCategory[category].map((skill: any, idx: number) => (
              <motion.div key={idx} className="skill-card" variants={fadeSlideUp} {...cardHover}>
                <div className="icon">
                  {iconMap[skill.icon] || <FaStar />}
                </div>
                <h3 className="skill-name">
                  {skill.name.split('').map((letter: string, i: number) => (
                    <span key={i} className="letter" style={{ animationDelay: `${i * 0.05}s` }}>
                      {letter === ' ' ? '\u00A0' : letter}
                    </span>
                  ))}
                </h3>
                <p className="skill-description">{skill.description}</p>
              </motion.div>
            ))}
          </motion.div>
        </div>
      ))}
    </div>
  );
};

export default Skills;
