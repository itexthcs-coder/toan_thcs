import sys
from PyQt5.QtWidgets import QApplication, QColorDialog, QMainWindow, QSplitter, QTreeWidget, QSpacerItem, QSizePolicy, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox, QScrollBar, QHeaderView, QMenu, QGridLayout
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational, expand, simplify, integrate
import random
import math
from sympy import Rational
from fractions import Fraction as frac
from random import randint
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
from sympy import symbols, Eq, solve
import numpy as np
from PyQt5.QtGui import QIcon
from math import factorial
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QTextDocument
from subprocess import run, CalledProcessError
import shutil
from PyQt5.QtWidgets import QProgressBar
from docx import Document
from PyQt5 import QtGui
import re
import pandas as pd
from PyQt5.QtGui import QPixmap
import subprocess
import platform
import json
from decimal import Decimal, ROUND_HALF_UP
from PyQt5.QtWidgets import QComboBox, QPushButton, QVBoxLayout, QWidget
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QSpinBox, QTreeWidget, QTreeWidgetItem, QCheckBox, QTextEdit, QPushButton, QHBoxLayout
from random import randint, choice, shuffle
from sympy import latex
from fractions import Fraction
from collections import Counter
from random import sample
import shutil
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget
from PyQt5.QtCore import Qt
import qrcode
import json
import glob
import os
import platform
import subprocess
import hashlib
import base64
from datetime import datetime, timedelta
from PyQt5.QtWidgets import (QApplication, QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox)
from sympy import symbols, solve, Lt
import re
import pyperclip
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)

import google.generativeai as genai
from sympy.abc import x, y, z, t
import sys
import os
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QPushButton, QLabel, QFileDialog, QMessageBox
)
from pdf2image import convert_from_path
from math import degrees
import openpyxl
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font
from openpyxl.utils import get_column_letter
from sympy import simplify, collect
from itertools import combinations
import itertools
from PyQt5.QtCore import QSettings
import sys
import os
import platform
import subprocess
import hashlib
import time
from datetime import datetime, timedelta
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea
)
from PyQt5.QtWidgets import QCheckBox
from PyQt5.QtGui import QPainter, QColor, QPen
from PyQt5.QtCore import Qt, QPropertyAnimation, pyqtProperty
from functools import wraps
import re
import uuid
import json, base64
from datetime import datetime
from nacl.signing import VerifyKey
from nacl.encoding import HexEncoder
from nacl.exceptions import BadSignatureError
import sys
import numpy as np
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QPushButton, QDialog, 
    QVBoxLayout, QHBoxLayout, QTabWidget, QWidget, 
    QLabel, QSlider, QDoubleSpinBox, QGroupBox
)
from PyQt5.QtCore import Qt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from mpl_toolkits.mplot3d import Axes3D

def bt_dang6_p1_b2_c9_hh8(self):
    # Dạng 6: Nhận diện tam giác đồng dạng g.g qua số đo góc (có hình vẽ)
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        gM = random.choice([55, 60, 65, 70, 75])
        gN = random.choice([40, 45, 50, 55])
        if gM == gN:
            gN += 5
            
        du = ['$\\Delta MNP \\backsim \\Delta QRS$']
        da = random.choice(du)
        
        s = [
            '$\\Delta MNP \\backsim \\Delta SRQ$',
            '$\\Delta MNP \\backsim \\Delta RQS$',
            '$\\Delta MNP \\backsim \\Delta QSR$',
            '$\\Delta MNP \\backsim \\Delta RSQ$'
        ]
        
        das1 = random.choice(s)
        s.remove(das1)
        das2 = random.choice(s)
        s.remove(das2)
        das3 = random.choice(s)
        
        hinh_ve = ('''\n\\begin{center}
\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]
    \\coordinate (M) at (0,0);
    \\coordinate (N) at (3.2,0);
    \\coordinate (P) at (1.3,2.2);
    \\draw[line width=1pt] (M)--(N)--(P)--cycle;
    \\fill (M) circle (1pt) node[below left] {$M$};
    \\fill (N) circle (1pt) node[below right] {$N$};
    \\fill (P) circle (1pt) node[above] {$P$};
    \\node at (0.65,0.3) {$%s^\\circ$};
    \\node at (2.45,0.3) {$%s^\\circ$};

    \\coordinate (Q) at (4.5,0);
    \\coordinate (R) at (6.9,0);
    \\coordinate (S) at (5.5,1.65);
    \\draw[line width=1pt] (Q)--(R)--(S)--cycle;
    \\fill (Q) circle (1pt) node[below left] {$Q$};
    \\fill (R) circle (1pt) node[below right] {$R$};
    \\fill (S) circle (1pt) node[above] {$S$};
    \\node at (5.1,0.28) {$%s^\\circ$};
    \\node at (6.2,0.28) {$%s^\\circ$};
\\end{tikzpicture}
\\end{center}''' % (gM, gN, gM, gN))
        
        noidungcauhoi = ('''Cho $\\Delta MNP$ có $\\widehat{M} = %s^\\circ$, $\\widehat{N} = %s^\\circ$ và $\\Delta QRS$ có $\\widehat{Q} = %s^\\circ$, $\\widehat{R} = %s^\\circ$ (như hình vẽ). Kí hiệu đồng dạng nào sau đây viết đúng thứ tự đỉnh?%s'''
                         % (gM, gN, gM, gN, hinh_ve))
        
        da_d = ('\\True ' + str(da))
        da_s1 = str(das1)
        da_s2 = str(das2)
        da_s3 = str(das3)
        
        list_1 = [da_d, da_s1, da_s2, da_s3]
        random.shuffle(list_1)
        
        loigiai = ('''Xét $\\Delta MNP$ và $\\Delta QRS$ có:\\\\
    $\\widehat{M} = \\widehat{Q} = %s^\\circ$ (giả thiết);\\\\
    $\\widehat{N} = \\widehat{R} = %s^\\circ$ (giả thiết).\\\\
    Do đó $\\Delta MNP \\backsim \\Delta QRS$ (g.g) với các đỉnh tương ứng là $M$ với $Q$, $N$ với $R$, $P$ với $S$.'''
                   % (gM, gN))

    # Xuất câu trắc nghiệm
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\choice \n' +
               '{' + str(list_1[1]) + '}\n' +
               '{' + str(list_1[2]) + '}\n' +
               '{' + str(list_1[3]) + '}\n' +
               '{' + str(list_1[0]) + '}\n' +
               '\\loigiai{' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
