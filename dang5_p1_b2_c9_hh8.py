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

def bt_dang5_p1_b2_c9_hh8(self):
    # Dạng 5: Nhận diện tam giác đồng dạng c.g.c qua yếu tố góc và cạnh (có hình vẽ)
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        goc = random.choice([40, 45, 50, 55, 60, 65, 70])
        k = random.choice([2, 3])
        ab1 = random.choice([2, 3, 4])
        ac1 = random.choice([3, 4, 5])
        if ab1 == ac1:
            ac1 += 1
        ab = ab1 * k
        ac = ac1 * k
        
        du = ['$\Delta ABC \\backsim \\Delta A\'B\'C\'$ (c.g.c)']
        da = random.choice(du)
        
        s = [
            '$\\Delta ABC \\backsim \\Delta A\'B\'C\'$ (g.g)',
            '$\\Delta ABC \\backsim \\Delta A\'C\'B\'$ (c.g.c)',
            '$\\Delta ABC$ không đồng dạng với $\\Delta A\'B\'C\'$',
            '$\\Delta ABC \\backsim \\Delta A\'B\'C\'$ (c.c.c)'
        ]
        
        das1 = random.choice(s)
        s.remove(das1)
        das2 = random.choice(s)
        s.remove(das2)
        das3 = random.choice(s)
        
        hinh_ve = ('''\n\\begin{center}
\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]
    \\coordinate (A) at (0,0);
    \\coordinate (B) at (3.2,0);
    \\coordinate (C) at (1.5,2.4);
    \\draw[line width=1pt] (A)--(B)--(C)--cycle;
    \\fill (A) circle (1pt) node[below left] {$A$};
    \\fill (B) circle (1pt) node[below right] {$B$};
    \\fill (C) circle (1pt) node[above] {$C$};
    \\node[below] at ($(A)!0.5!(B)$) {$%s$};
    \\node[left] at ($(A)!0.5!(C)$) {$%s$};
    \\node at (0.65,0.35) {$%s^\\circ$};

    \\coordinate (A1) at (4.8,0);
    \\coordinate (B1) at (6.8,0);
    \\coordinate (C1) at (5.7,1.5);
    \\draw[line width=1pt] (A1)--(B1)--(C1)--cycle;
    \\fill (A1) circle (1pt) node[below left] {$A'$};
    \\fill (B1) circle (1pt) node[below right] {$B'$};
    \\fill (C1) circle (1pt) node[above] {$C'$};
    \\node[below] at ($(A1)!0.5!(B1)$) {$%s$};
    \\node[left] at ($(A1)!0.5!(C1)$) {$%s$};
    \\node at (5.45,0.32) {$%s^\\circ$};
\\end{tikzpicture}
\\end{center}''' % (ab, ac, goc, ab1, ac1, goc))
        
        noidungcauhoi = ('''Cho $\\Delta ABC$ và $\\Delta A\'B\'C\'$ có $\\widehat{A} = \\widehat{A'} = %s^\\circ$, $AB = %s\\text{ cm}$, $AC = %s\\text{ cm}$, $A'B' = %s\\text{ cm}$, $A'C' = %s\\text{ cm}$ (như hình vẽ). Phát biểu nào sau đây đúng?%s'''
                         % (goc, ab, ac, ab1, ac1, hinh_ve))
        
        da_d = ('\\True ' + str(da))
        da_s1 = str(das1)
        da_s2 = str(das2)
        da_s3 = str(das3)
        
        list_1 = [da_d, da_s1, da_s2, da_s3]
        random.shuffle(list_1)
        
        loigiai = ('''Xét $\\Delta ABC$ và $\\Delta A\'B\'C\'$ có:\\\\
    $\\dfrac{AB}{A'B'} = \\dfrac{%s}{%s} = %s$ và $\\dfrac{AC}{A'C'} = \\dfrac{%s}{%s} = %s$, suy ra $\\dfrac{AB}{A'B'} = \\dfrac{AC}{A'C'}$.\\\\
    Lại có góc xen giữa hai cặp cạnh đó là $\\widehat{A} = \\widehat{A'} = %s^\\circ$.\\\\
    Do đó $\\Delta ABC \\backsim \\Delta A\'B\'C\'$ (c.g.c).'''
                   % (ab, ab1, k, ac, ac1, k, goc))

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
