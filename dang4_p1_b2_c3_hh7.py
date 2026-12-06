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
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational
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
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP

def bt_dang4_p1_b2_c3_hh7(self):
    # Dạng 4: Nhận biết cặp góc trong cùng phía qua hình vẽ đánh số góc
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        d1, d2, d3 = random.choice([
            ('c', 'a', 'b'),
            ('d', 'x', 'y'),
            ('t', 'm', 'n')
        ])
        A_pt, B_pt = random.choice([
            ('A', 'B'),
            ('M', 'N'),
            ('H', 'K')
        ])
        
        # Theo quy ước Hình 3.16 trong SGK:
        # Tại A: 1 (dưới-trái), 2 (trên-trái), 3 (trên-phải), 4 (dưới-phải)
        # Tại B: 1 (dưới-trái), 2 (trên-trái), 3 (trên-phải), 4 (dưới-phải)
        # So le trong: (A1, B3) và (A4, B2)
        # Đồng vị: (A1, B1), (A2, B2), (A3, B3), (A4, B4)
        # Trong cùng phía: (A1, B2) và (A4, B3)
        
        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (1.5,2.2);\n'
            '\\coordinate (B) at (2.2,0.4);\n'
            '\\draw[line width=1pt] (-0.5,2.0)--(3.8,2.4) node[above] {$%s$};\n'
            '\\draw[line width=1pt] (-0.5,0.6)--(3.8,0.2) node[below] {$%s$};\n'
            '\\draw[line width=1pt] (1.0,3.4)--(2.7,-0.8) node[right] {$%s$};\n'
            '\\fill (A) circle (1pt) node[above right=4pt] {$%s$};\n'
            '\\fill (B) circle (1pt) node[below left=4pt] {$%s$};\n'
            '\\node at (1.22,1.90) {$1$};\n'
            '\\node at (1.28,2.45) {$2$};\n'
            '\\node at (1.82,2.48) {$3$};\n'
            '\\node at (1.76,1.95) {$4$};\n'
            '\\node at (1.92,0.12) {$1$};\n'
            '\\node at (1.98,0.68) {$2$};\n'
            '\\node at (2.52,0.72) {$3$};\n'
            '\\node at (2.46,0.16) {$4$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        ) % (d2, d3, d1, A_pt, B_pt)
        
        cap_chon = random.choice([
            ('\\widehat{%s_1}' % A_pt, '\\widehat{%s_2}' % B_pt,
             ['\\widehat{%s_1}' % B_pt, '\\widehat{%s_3}' % B_pt, '\\widehat{%s_4}' % B_pt, '\\widehat{%s_3}' % A_pt]),
            ('\\widehat{%s_4}' % A_pt, '\\widehat{%s_3}' % B_pt,
             ['\\widehat{%s_4}' % B_pt, '\\widehat{%s_2}' % B_pt, '\\widehat{%s_1}' % B_pt, '\\widehat{%s_2}' % A_pt])
        ])
        goc_hoi, goc_dung, ds_sai = cap_chon
        
        du = ['$%s$' % goc_dung]
        da = random.choice(du)
        s = ['$%s$' % x for x in ds_sai]
        das1 = random.choice(s); s.remove(das1)
        das2 = random.choice(s); s.remove(das2)
        das3 = random.choice(s)
        
        noidungcauhoi = (
            '''Cho đường thẳng $%s$ cắt hai đường thẳng $%s$ và $%s$ lần lượt tại $%s$ và $%s$, các góc tạo thành được đánh số như hình vẽ dưới đây. Góc nào sau đây ở vị trí trong cùng phía với góc $%s$?\\
%s'''
        ) % (d1, d2, d3, A_pt, B_pt, goc_hoi, hinh_ve)
        
        da_d = ('\\True ' + str(da))
        da_s1 = str(das1)
        da_s2 = str(das2)
        da_s3 = str(das3)
        
        list_1 = [da_d, da_s1, da_s2, da_s3]
        random.shuffle(list_1)
        
        loigiai = (
            '''Quan sát hình vẽ, ta phân loại các cặp góc tạo bởi đường thẳng $%s$ cắt hai đường thẳng $%s$ và $%s$ như sau:\\\\
- Hai cặp góc so le trong là: $\\widehat{%s_1}$ và $\\widehat{%s_3}$; $\\widehat{%s_4}$ và $\\widehat{%s_2}$.\\\\
- Bốn cặp góc đồng vị là: $\\widehat{%s_1}$ và $\\widehat{%s_1}$; $\\widehat{%s_2}$ và $\\widehat{%s_2}$; $\\widehat{%s_3}$ và $\\widehat{%s_3}$; $\\widehat{%s_4}$ và $\\widehat{%s_4}$.\\\\
- Hai cặp góc trong cùng phía là: $\\widehat{%s_1}$ và $\\widehat{%s_2}$; $\\widehat{%s_4}$ và $\\widehat{%s_3}$.\\\\
Vậy góc ở vị trí trong cùng phía với góc $%s$ là góc $%s$.'''
        ) % (
            d1, d2, d3,
            A_pt, B_pt, A_pt, B_pt,
            A_pt, B_pt, A_pt, B_pt, A_pt, B_pt, A_pt, B_pt,
            A_pt, B_pt, A_pt, B_pt,
            goc_hoi, goc_dung
        )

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
