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


def bt_dang11_p1_b4_c9_hh8(self):
    # Dạng 11: Tìm độ dài cạnh còn thiếu nhờ tỉ số đồng dạng (góc nhọn)
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        ab = random.choice([4, 6, 8, 10])
        ac = random.choice([6, 8, 12, 14])
        while ab == ac:
            ac = random.choice([6, 8, 12, 14])
        k_num = random.choice([3, 5])
        k_den = 2
        mn = int(ab * k_num / k_den)
        mp = int(ac * k_num / k_den)
        
        da_dung = '$%s\\text{ cm}$' % mp
        s_vals = [
            mn + abs(ac - ab),
            mp + 3,
            mp - 2,
            ac + mn - ab,
            mp + 5,
            ac + 2
        ]
        s_vals = list(set([v for v in s_vals if v != mp and v > 0]))
        s = ['$%s\\text{ cm}$' % v for v in s_vals]
        
        du = [da_dung]
        da = random.choice(du)
        das1 = random.choice(s)
        s.remove(das1)
        das2 = random.choice(s)
        s.remove(das2)
        das3 = random.choice(s)
        
        hinh_tikz = '''\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (A) at (0,0);
\\coordinate (B) at (0,2);
\\coordinate (C) at (2.8,0);
\\draw[line width=1pt] (A)--(B)--(C)--cycle;
\\draw[line width=1pt] (0,0.25)--(0.25,0.25)--(0.25,0);
\\fill (A) circle (1pt) node[below left] {$A$};
\\fill (B) circle (1pt) node[above left] {$B$};
\\fill (C) circle (1pt) node[below right] {$C$};
\\path (A)--(B) node[midway, left] {$%s$};
\\path (A)--(C) node[midway, below] {$%s$};
\\coordinate (M) at (4.5,0);
\\coordinate (N) at (4.5,2.6);
\\coordinate (P) at (8.1,0);
\\draw[line width=1pt] (M)--(N)--(P)--cycle;
\\draw[line width=1pt] (4.5,0.25)--(4.75,0.25)--(4.75,0);
\\fill (M) circle (1pt) node[below left] {$M$};
\\fill (N) circle (1pt) node[above left] {$N$};
\\fill (P) circle (1pt) node[below right] {$P$};
\\path (M)--(N) node[midway, left] {$%s$};
\\path (M)--(P) node[midway, below] {$?$};
\\end{tikzpicture}
\\end{center}''' % (ab, ac, mn)
        
        noidungcauhoi = ('''Cho $\\triangle ABC$ vuông tại $A$ và $\\triangle MNP$ vuông tại $M$ có $\\widehat{C} = \\widehat{P}$. Biết $AB = %s\\text{ cm}, AC = %s\\text{ cm}, MN = %s\\text{ cm}$. Độ dài cạnh $MP$ là
%s''' % (ab, ac, mn, hinh_tikz))
        
        da_d = ('\\True ' + str(da))
        da_s1 = str(das1)
        da_s2 = str(das2)
        da_s3 = str(das3)
        list_1 = [da_d, da_s1, da_s2, da_s3]
        random.shuffle(list_1)
        
        loigiai = ('''Xét $\\triangle ABC$ vuông tại $A$ và $\\triangle MNP$ vuông tại $M$ có $\\widehat{C} = \\widehat{P}$.\\
Suy ra $\\triangle ABC \\backsim \\triangle MNP$ (một cặp góc nhọn bằng nhau).\\
Do đó ta có tỉ lệ thức:\\
$$\\frac{AB}{MN} = \\frac{AC}{MP} \\Rightarrow \\frac{%s}{%s} = \\frac{%s}{MP}.$$\\
Suy ra $MP = \\frac{%s \\cdot %s}{%s} = %s\\text{ (cm)}$.'''
                   % (ab, mn, ac, ac, mn, ab, mp))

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
