import React, { useEffect, useState, useLayoutEffect } from 'react';
import { motion } from 'framer-motion';
import './Projects.css';
import { staggerContainer, fadeSlideUp, cardHover } from '../motion';
import { Project } from '../types';
import { projectsData } from '../data/constants';


interface ProjectsProps {
  items?: Project[];
  heading?: string;
  intro?: React.ReactNode;
}

const Projects: React.FC<ProjectsProps> = ({ items = projectsData, heading, intro }) => {
  const [projects, setProjects] = useState<Project[]>([])

  useLayoutEffect(() => {
    window.scrollTo(0, 0);
  }, []);

  useEffect(() => {
    async function fetchProjects() {
      const data = items;
      setProjects(data);
    }

    fetchProjects()
  }, [items])

  if (projects.length === 0) return <div>Loading...</div>;

  return (
    <div className="projects-container">
      {heading && <h2 className="projects-heading">{heading}</h2>}
      {intro && <p className="projects-intro">{intro}</p>}
      <motion.div
        className="projects-grid"
        variants={staggerContainer(0.08)}
        initial="hidden"
        whileInView="visible"
        viewport={{ once: true, amount: 0.1 }}
      >
        {projects.map((project, index) => (
          <motion.a
            key={index}
            href={project.websiteUrl.trim() || undefined}
            target={project.websiteUrl.trim() ? "_blank" : undefined}
            rel="noopener noreferrer"
            className="project-card"
            variants={fadeSlideUp}
            {...cardHover}
          >
            <img src={project.image} alt={project.title} className="project-image" />
            <div className="project-details">
              {project.category && <span className="project-category">{project.category}</span>}
              <h3>{project.title}</h3>
              <p>{project.description}</p>
              <div className="tech-used">
                {project.techUsed.split(', ').map((tech, i) => (
                  <span key={i} className="tech-badge">
                    {tech}
                  </span>
                ))}
              </div>
            </div>
          </motion.a>
        ))}
      </motion.div>
    </div>
  );
};

export default Projects;
