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

def bt_dang4_p1_b2_c9_hh8(self):
    # Dạng 4: Xác định tỉ số đồng dạng c.c.c qua số đo (có hình vẽ và bảng minh họa)
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        bo_goc = [(3, 4, 5), (4, 5, 6), (5, 6, 7), (3, 5, 6), (4, 6, 7)]
        a, b, c = random.choice(bo_goc)
        k_inv = random.choice([2, 3, 4])
        x, y, z = a * k_inv, b * k_inv, c * k_inv
        
        du = ['$\\dfrac{1}{%s}$' % k_inv]
        da = random.choice(du)
        
        s = [
            '$%s$' % k_inv,
            '$\\dfrac{%s}{%s}$' % (a, b),
            '$\\dfrac{%s}{%s}$' % (b, c),
            '$\\dfrac{1}{%s}$' % (k_inv + 1)
        ]
        
        das1 = random.choice(s)
        s.remove(das1)
        das2 = random.choice(s)
        s.remove(das2)
        das3 = random.choice(s)
        
        hinh_ve = ('''\n\\begin{center}
\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]
    \\coordinate (B) at (0,0);
    \\coordinate (C) at (2.4,0);
    \\coordinate (A) at (0.8,1.6);
    \\draw[line width=1pt] (A)--(B)--(C)--cycle;
    \\fill (A) circle (1pt) node[above] {$A$};
    \\fill (B) circle (1pt) node[left] {$B$};
    \\fill (C) circle (1pt) node[right] {$C$};
    \\node[left] at ($(A)!0.5!(B)$) {$%s$};
    \\node[below] at ($(B)!0.5!(C)$) {$%s$};
    \\node[right] at ($(A)!0.5!(C)$) {$%s$};
    
    \\coordinate (Y) at (4.2,0);
    \\coordinate (Z) at (7.8,0);
    \\coordinate (X) at (5.4,2.4);
    \\draw[line width=1pt] (X)--(Y)--(Z)--cycle;
    \\fill (X) circle (1pt) node[above] {$X$};
    \\fill (Y) circle (1pt) node[left] {$Y$};
    \\fill (Z) circle (1pt) node[right] {$Z$};
    \\node[left] at ($(X)!0.5!(Y)$) {$%s$};
    \\node[below] at ($(Y)!0.5!(Z)$) {$%s$};
    \\node[right] at ($(X)!0.5!(Z)$) {$%s$};
\\end{tikzpicture}
\\end{center}''' % (a, b, c, x, y, z))
        
        noidungcauhoi = ('''Cho $\\Delta ABC$ có $AB = %s\\text{ cm}$, $BC = %s\\text{ cm}$, $CA = %s\\text{ cm}$ và $\\Delta XYZ$ có $XY = %s\\text{ cm}$, $YZ = %s\\text{ cm}$, $ZX = %s\\text{ cm}$ (như hình vẽ). Tỉ số đồng dạng của $\\Delta ABC$ và $\\Delta XYZ$ là:%s'''
                         % (a, b, c, x, y, z, hinh_ve))
        
        da_d = ('\\True ' + str(da))
        da_s1 = str(das1)
        da_s2 = str(das2)
        da_s3 = str(das3)
        
        list_1 = [da_d, da_s1, da_s2, da_s3]
        random.shuffle(list_1)
        
        bang_ti_so = ('''\\\\
    \\begin{center}
    \\begin{tabular}{|c|c|c|c|}
    \\hline
    \\textbf{Cặp cạnh tương ứng} & $(AB, XY)$ & $(BC, YZ)$ & $(CA, ZX)$ \\\\
    \\hline
    \\textbf{Độ dài (cm)} & $(%s, %s)$ & $(%s, %s)$ & $(%s, %s)$ \\\\
    \\hline
    \\textbf{Tỉ số} & $\\dfrac{1}{%s}$ & $\\dfrac{1}{%s}$ & $\\dfrac{1}{%s}$ \\\\
    \\hline
    \\end{tabular}
    \\end{center}''' % (a, x, b, y, c, z, k_inv, k_inv, k_inv))
        
        loigiai = ('''Xét $\\Delta ABC$ và $\\Delta XYZ$, ta lập bảng so sánh tỉ số các cặp cạnh tương ứng:%s
    Ta có $\\dfrac{AB}{XY} = \\dfrac{BC}{YZ} = \\dfrac{CA}{ZX} = \\dfrac{1}{%s}$.\\\\
    Vậy $\\Delta ABC \\backsim \\Delta XYZ$ (c.c.c) theo tỉ số đồng dạng là $\\dfrac{1}{%s}$.'''
                   % (bang_ti_so, k_inv, k_inv))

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
