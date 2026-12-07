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


def bt_dang15_p1_b4_c9_hh8(self):
    # Dạng 15: Lập hệ thức tích từ hai đường cao của tam giác nhọn
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        bo_tam_giac = [
            ('ABC', 'A', 'B', 'C', 'D', 'E', 'F', 'H'),
            ('MNP', 'M', 'N', 'P', 'D', 'E', 'F', 'I'),
            ('DEF', 'D', 'E', 'F', 'M', 'N', 'P', 'K')
        ]
        tg, a, b, c, d, e, f, h = random.choice(bo_tam_giac)
        
        da_dung = '$%s%s \\cdot %s%s = %s%s \\cdot %s%s$' % (h, a, h, d, h, b, h, e)
        s = [
            '$%s%s \\cdot %s%s = %s%s \\cdot %s%s$' % (h, a, h, b, h, d, h, e),
            '$%s%s \\cdot %s%s = %s%s \\cdot %s%s$' % (h, a, h, e, h, b, h, d),
            '$%s%s \\cdot %s%s = %s%s \\cdot %s%s$' % (a, d, h, d, b, e, h, e),
            '$%s%s + %s%s = %s%s + %s%s$' % (h, a, h, d, h, b, h, e)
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
\\coordinate (B) at (0,0);
\\coordinate (C) at (4.5,0);
\\coordinate (A) at (1.5,3.2);
\\coordinate (D) at (1.5,0);
\\coordinate (E) at (2.82,1.79);
\\coordinate (F) at (0.81,1.73);
\\coordinate (H) at (1.5,1.41);
\\draw[line width=1pt] (A)--(B)--(C)--cycle;
\\draw[line width=1pt] (A)--(D) (B)--(E) (C)--(F);
\\draw[line width=1pt] (1.5,0.22)--(1.72,0.22)--(1.72,0);
\\fill (A) circle (1pt) node[above] {$%s$};
\\fill (B) circle (1pt) node[below left] {$%s$};
\\fill (C) circle (1pt) node[below right] {$%s$};
\\fill (D) circle (1pt) node[below] {$%s$};
\\fill (E) circle (1pt) node[above right] {$%s$};
\\fill (F) circle (1pt) node[above left] {$%s$};
\\fill (H) circle (1pt) node[below left] {$%s$};
\\end{tikzpicture}
\\end{center}''' % (a, b, c, d, e, f, h)
        
        noidungcauhoi = ('''Cho tam giác nhọn $%s$ có các đường cao $%s%s, %s%s, %s%s$ đồng quy tại trực tâm $%s$. Đẳng thức nào sau đây đúng?
%s''' % (tg, a, d, b, e, c, f, h, hinh_tikz))
        
        da_d = ('\\True ' + str(da))
        da_s1 = str(das1)
        da_s2 = str(das2)
        da_s3 = str(das3)
        list_1 = [da_d, da_s1, da_s2, da_s3]
        random.shuffle(list_1)
        
        loigiai = ('''Hai tam giác vuông $%s%s%s$ (vuông tại $%s$) và $%s%s%s$ (vuông tại $%s$) có:\\
$$\\widehat{%s%s%s} = \\widehat{%s%s%s} \\text{ (hai góc đối đỉnh)}.$$\\
Do đó $\\triangle %s%s%s \\backsim \\triangle %s%s%s$ (một cặp góc nhọn bằng nhau).\\
Suy ra $\\frac{%s%s}{%s%s} = \\frac{%s%s}{%s%s}$ hay $%s%s \\cdot %s%s = %s%s \\cdot %s%s$.'''
                   % (a, h, e, e, b, h, d, d, a, h, e, b, h, d, a, h, e, b, h, d, h, a, h, b, h, e, h, d, h, a, h, d, h, b, h, e))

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
