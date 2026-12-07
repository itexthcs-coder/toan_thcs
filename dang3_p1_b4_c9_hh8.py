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


def bt_dang3_p1_b4_c9_hh8(self):
    # Dạng 3: Xác định đúng thứ tự đỉnh tương ứng khi viết kí hiệu đồng dạng
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        bo_dinh = [
            ('MNP', 'M', 'N', 'P', 'IHK', 'H', 'K', 'I'),
            ('ABC', 'A', 'B', 'C', 'EDF', 'D', 'F', 'E'),
            ('DEF', 'E', 'D', 'F', 'PQR', 'Q', 'R', 'P'),
            ('HIK', 'I', 'H', 'K', 'MNP', 'N', 'P', 'M')
        ]
        tg1, v1, g1, c1, tg2, v2, g2, c2 = random.choice(bo_dinh)
        
        # tg1 có đỉnh vuông v1, góc nhọn g1, đỉnh còn lại c1
        # tg2 có đỉnh vuông v2, góc nhọn g2 = g1, đỉnh còn lại c2
        da_dung = '$\\triangle %s%s%s \\backsim \\triangle %s%s%s$' % (v1, g1, c1, v2, g2, c2)
        s = [
            '$\\triangle %s%s%s \\backsim \\triangle %s%s%s$' % (v1, g1, c1, v2, c2, g2),
            '$\\triangle %s%s%s \\backsim \\triangle %s%s%s$' % (v1, g1, c1, g2, v2, c2),
            '$\\triangle %s%s%s \\backsim \\triangle %s%s%s$' % (g1, v1, c1, v2, g2, c2),
            '$\\triangle %s%s%s \\backsim \\triangle %s%s%s$' % (v1, g1, c1, c2, g2, v2)
        ]
        
        du = [da_dung]
        da = random.choice(du)
        das1 = random.choice(s)
        s.remove(das1)
        das2 = random.choice(s)
        s.remove(das2)
        das3 = random.choice(s)
        
        hinh_tikz = '''\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (V1) at (0,0);
\\coordinate (G1) at (0,2);
\\coordinate (C1) at (3,0);
\\draw[line width=1pt] (V1)--(G1)--(C1)--cycle;
\\draw[line width=1pt] (0,0.25)--(0.25,0.25)--(0.25,0);
\\fill (V1) circle (1pt) node[below left] {$%s$};
\\fill (G1) circle (1pt) node[above left] {$%s$};
\\fill (C1) circle (1pt) node[below right] {$%s$};
\\coordinate (V2) at (4.5,0);
\\coordinate (G2) at (4.5,1.5);
\\coordinate (C2) at (6.75,0);
\\draw[line width=1pt] (V2)--(G2)--(C2)--cycle;
\\draw[line width=1pt] (4.5,0.25)--(4.75,0.25)--(4.75,0);
\\fill (V2) circle (1pt) node[below left] {$%s$};
\\fill (G2) circle (1pt) node[above left] {$%s$};
\\fill (C2) circle (1pt) node[below right] {$%s$};
\\end{tikzpicture}
\\end{center}''' % (v1, g1, c1, v2, g2, c2)
        
        noidungcauhoi = ('''Cho $\\triangle %s$ vuông tại $%s$ và $\\triangle %s$ vuông tại $%s$ có $\\widehat{%s} = \\widehat{%s}$. Cách viết kí hiệu đồng dạng nào sau đây là đúng?
%s''' % (tg1, v1, tg2, v2, g1, g2, hinh_tikz))
        
        da_d = ('\\True ' + str(da))
        da_s1 = str(das1)
        da_s2 = str(das2)
        da_s3 = str(das3)
        list_1 = [da_d, da_s1, da_s2, da_s3]
        random.shuffle(list_1)
        
        loigiai = ('''Xét $\\triangle %s%s%s$ và $\\triangle %s%s%s$ có:\\
- $\\widehat{%s} = \\widehat{%s} = 90^\\circ$ nên đỉnh $%s$ tương ứng với đỉnh $%s$.\\
- $\\widehat{%s} = \\widehat{%s}$ nên đỉnh $%s$ tương ứng với đỉnh $%s$.\\
- Do đó đỉnh $%s$ tương ứng với đỉnh $%s$.\\
Vậy cách viết đúng thứ tự các đỉnh tương ứng là $\\triangle %s%s%s \\backsim \\triangle %s%s%s$.'''
                   % (v1, g1, c1, v2, g2, c2, v1, v2, v1, v2, g1, g2, g1, g2, c1, c2, v1, g1, c1, v2, g2, c2))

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
