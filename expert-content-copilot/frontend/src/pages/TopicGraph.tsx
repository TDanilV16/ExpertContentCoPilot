import { useState, useRef, useMemo } from 'react';
import { Canvas, useFrame } from '@react-three/fiber';
import { OrbitControls, Text, Line } from '@react-three/drei';
import * as THREE from 'three';
import { Box, Typography, Paper, Button } from '@mui/material';
import { useQuery } from '@tanstack/react-query';
import { topicsApi } from '../services/api';

interface Node {
  id: number;
  name: string;
  category: string | null;
  color: string;
  description: string | null;
  position: [number, number, number];
}

interface Link {
  source: number;
  target: number;
}

function NodeSphere({ node, onSelect }: { node: Node; onSelect: (node: Node) => void }) {
  const meshRef = useRef<THREE.Mesh>(null);
  
  useFrame((state) => {
    if (meshRef.current) {
      meshRef.current.position.x = node.position[0] + Math.sin(state.clock.elapsedTime * 0.5 + node.id) * 0.5;
      meshRef.current.position.y = node.position[1] + Math.cos(state.clock.elapsedTime * 0.3 + node.id) * 0.3;
    }
  });

  return (
    <group>
      <mesh
        ref={meshRef}
        position={node.position}
        onClick={() => onSelect(node)}
      >
        <sphereGeometry args={[0.8, 32, 32]} />
        <meshStandardMaterial color={node.color} emissive={node.color} emissiveIntensity={0.3} />
      </mesh>
      <Text
        position={[node.position[0], node.position[1] + 1.2, node.position[2]]}
        fontSize={0.5}
        color="white"
        anchorX="center"
        anchorY="middle"
      >
        {node.name}
      </Text>
    </group>
  );
}

function ConnectionLine({ start, end }: { start: [number, number, number]; end: [number, number, number] }) {
  const points = useMemo(() => [new THREE.Vector3(...start), new THREE.Vector3(...end)], [start, end]);
  
  return (
    <Line
      points={points}
      color="#666"
      lineWidth={1}
      transparent
      opacity={0.5}
    />
  );
}

function GraphScene({ nodes, links, onSelectNode }: { nodes: Node[]; links: Link[]; onSelectNode: (node: Node) => void }) {
  return (
    <>
      <ambientLight intensity={0.5} />
      <pointLight position={[10, 10, 10]} intensity={1} />
      <pointLight position={[-10, -10, -10]} intensity={0.5} />
      
      {nodes.map((node) => (
        <NodeSphere key={node.id} node={node} onSelect={onSelectNode} />
      ))}
      
      {links.map((link, index) => {
        const sourceNode = nodes.find(n => n.id === link.source);
        const targetNode = nodes.find(n => n.id === link.target);
        if (sourceNode && targetNode) {
          return (
            <ConnectionLine
              key={index}
              start={sourceNode.position}
              end={targetNode.position}
            />
          );
        }
        return null;
      })}
      
      <OrbitControls />
    </>
  );
}

export default function TopicGraph() {
  const [selectedNode, setSelectedNode] = useState<Node | null>(null);

  const { data: graphData } = useQuery({
    queryKey: ['graph'],
    queryFn: async () => {
      const response = await topicsApi.getGraphData();
      return response.data;
    },
  });

  // Generate positions for nodes
  const nodesWithPositions: Node[] = useMemo(() => {
    if (!graphData?.nodes) return [];
    
    const angleStep = (2 * Math.PI) / graphData.nodes.length;
    const radius = 5;
    
    return graphData.nodes.map((node, index) => ({
      ...node,
      position: [
        Math.cos(angleStep * index) * radius,
        Math.sin(angleStep * index) * radius,
        (Math.random() - 0.5) * 3,
      ] as [number, number, number],
    }));
  }, [graphData]);

  const defaultNodes: Node[] = [
    { id: 1, name: 'AI/ML', category: 'tech', color: '#00994c', description: 'Искусственный интеллект', position: [5, 0, 0] },
    { id: 2, name: 'React', category: 'frontend', color: '#006699', description: 'Frontend фреймворк', position: [2.5, 4.33, 0] },
    { id: 3, name: 'FastAPI', category: 'backend', color: '#003366', description: 'Backend фреймворк', position: [-2.5, 4.33, 0] },
    { id: 4, name: 'PostgreSQL', category: 'database', color: '#ff9900', description: 'База данных', position: [-5, 0, 0] },
    { id: 5, name: 'Three.js', category: 'graphics', color: '#9900cc', description: '3D графика', position: [-2.5, -4.33, 0] },
    { id: 6, name: 'Docker', category: 'devops', color: '#0099cc', description: 'Контейнеризация', position: [2.5, -4.33, 0] },
  ];

  const displayNodes = nodesWithPositions.length > 0 ? nodesWithPositions : defaultNodes;

  return (
    <Box>
      <Typography variant="h4" fontWeight="bold" gutterBottom>
        3D Граф тем
      </Typography>
      
      <Paper sx={{ height: 'calc(100vh - 200px)', position: 'relative' }}>
        <Canvas camera={{ position: [0, 0, 15], fov: 60 }}>
          <GraphScene 
            nodes={displayNodes} 
            links={graphData?.links || []}
            onSelectNode={setSelectedNode}
          />
        </Canvas>
        
        {selectedNode && (
          <Paper
            sx={{
              position: 'absolute',
              bottom: 20,
              left: 20,
              p: 2,
              maxWidth: 300,
              backgroundColor: 'rgba(0, 51, 102, 0.9)',
              color: 'white',
            }}
          >
            <Typography variant="h6" sx={{ color: selectedNode.color }}>
              {selectedNode.name}
            </Typography>
            <Typography variant="body2" sx={{ mt: 1 }}>
              {selectedNode.description}
            </Typography>
            <Typography variant="caption" sx={{ mt: 1, display: 'block' }}>
              Категория: {selectedNode.category || 'N/A'}
            </Typography>
            <Button 
              size="small" 
              onClick={() => setSelectedNode(null)}
              sx={{ mt: 1, color: 'white' }}
            >
              Закрыть
            </Button>
          </Paper>
        )}
      </Paper>
    </Box>
  );
}
