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

def bt_dang11_p1_b2_c3_hh7(self):
    # Dạng 11: Tính số đo cặp góc so le trong còn lại (Thông hiểu - HĐ1)
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        alpha = random.choice([35, 40, 45, 50, 55, 60, 65, 70, 75, 80])
        beta = 180 - alpha
        
        d1, d2, d3 = random.choice([
            ('c', 'a', 'b'),
            ('d', 'x', 'y')
        ])
        A_pt, B_pt = random.choice([
            ('A', 'B'),
            ('M', 'N')
        ])
        
        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (1.5,2.2);\n'
            '\\coordinate (B) at (2.2,0.4);\n'
            '\\draw[line width=1pt] (-0.5,2.2)--(3.8,2.2) node[above] {$%s$};\n'
            '\\draw[line width=1pt] (-0.5,0.4)--(3.8,0.4) node[below] {$%s$};\n'
            '\\draw[line width=1pt] (1.0,3.4)--(2.7,-0.8) node[right] {$%s$};\n'
            '\\fill (A) circle (1pt) node[above right=4pt] {$%s$};\n'
            '\\fill (B) circle (1pt) node[below left=4pt] {$%s$};\n'
            '\\node at (1.25,1.92) {$1$};\n'
            '\\node at (1.28,2.45) {$2$};\n'
            '\\node at (1.82,2.45) {$3$};\n'
            '\\node at (1.76,1.95) {$4$};\n'
            '\\node at (1.92,0.12) {$1$};\n'
            '\\node at (1.98,0.68) {$2$};\n'
            '\\node at (2.52,0.68) {$3$};\n'
            '\\node at (2.46,0.14) {$4$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        ) % (d2, d3, d1, A_pt, B_pt)
        
        du = ['$\\widehat{%s_4} = \\widehat{%s_2} = %s^\\circ$' % (A_pt, B_pt, beta)]
        da = random.choice(du)
        
        s = [
            '$\\widehat{%s_4} = \\widehat{%s_2} = %s^\\circ$' % (A_pt, B_pt, alpha),
            '$\\widehat{%s_4} = \\widehat{%s_2} = %s^\\circ$' % (A_pt, B_pt, 90 - alpha if alpha < 90 else alpha - 20),
            '$\\widehat{%s_4} = %s^\\circ$ và $\\widehat{%s_2} = %s^\\circ$' % (A_pt, alpha, B_pt, beta),
            '$\\widehat{%s_4} = \\widehat{%s_2} = %s^\\circ$' % (A_pt, B_pt, beta - 10)
        ]
        das1 = random.choice(s); s.remove(das1)
        das2 = random.choice(s); s.remove(das2)
        das3 = random.choice(s)
        
        noidungcauhoi = (
            '''Đường thẳng $%s$ cắt hai đường thẳng phân biệt $%s$ và $%s$ lần lượt tại $%s$ và $%s$ như hình vẽ dưới đây. Biết cặp góc so le trong $\\widehat{%s_1} = \\widehat{%s_3} = %s^\\circ$. Số đo của cặp góc so le trong còn lại $\\widehat{%s_4}$ và $\\widehat{%s_2}$ là\\
%s'''
        ) % (d1, d2, d3, A_pt, B_pt, A_pt, B_pt, alpha, A_pt, B_pt, hinh_ve)
        
        da_d = ('\\True ' + str(da))
        da_s1 = str(das1)
        da_s2 = str(das2)
        da_s3 = str(das3)
        
        list_1 = [da_d, da_s1, da_s2, da_s3]
        random.shuffle(list_1)
        
        loigiai = (
            '''Vì $\\widehat{%s_1}$ và $\\widehat{%s_4}$ là hai góc kề bù nên:\\
$$\\widehat{%s_1} + \\widehat{%s_4} = 180^\\circ \\Rightarrow \\widehat{%s_4} = 180^\\circ - \\widehat{%s_1} = 180^\\circ - %s^\\circ = %s^\\circ.$$\\
Tương tự, vì $\\widehat{%s_2}$ và $\\widehat{%s_3}$ là hai góc kề bù nên:\\
$$\\widehat{%s_2} + \\widehat{%s_3} = 180^\\circ \\Rightarrow \\widehat{%s_2} = 180^\\circ - \\widehat{%s_3} = 180^\\circ - %s^\\circ = %s^\\circ.$$\\
Vậy $\\widehat{%s_4} = \\widehat{%s_2} = %s^\\circ$.'''
        ) % (
            A_pt, A_pt, A_pt, A_pt, A_pt, A_pt, alpha, beta,
            B_pt, B_pt, B_pt, B_pt, B_pt, B_pt, alpha, beta,
            A_pt, B_pt, beta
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
