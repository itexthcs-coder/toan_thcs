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

def bt_dang2_p1_b2_c3_hh7(self):
    # Dạng 2: Nhận biết khái niệm vị trí tương đối của hai góc
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        d1, d2, d3 = random.choice([
            ('c', 'a', 'b'),
            ('d', 'x', 'y'),
            ('m', 'u', 'v')
        ])
        A_pt, B_pt = random.choice([
            ('A', 'B'),
            ('M', 'N'),
            ('E', 'F')
        ])
        
        kieu = random.choice(['dong_vi', 'so_le_trong', 'trong_cung_phia'])
        if kieu == 'dong_vi':
            mo_ta = 'nằm ở cùng một phía đối với đường thẳng $%s$ và ở vị trí tương ứng (cùng phía trên hoặc cùng phía dưới) đối với hai đường thẳng $%s, %s$' % (d1, d2, d3)
            ten_dung = 'đồng vị'
            ten_sai = ['so le trong', 'kề bù', 'đối đỉnh', 'trong cùng phía']
        elif kieu == 'so_le_trong':
            mo_ta = 'nằm ở miền trong của hai đường thẳng $%s, %s$ và nằm về hai phía khác nhau của đường thẳng $%s$' % (d2, d3, d1)
            ten_dung = 'so le trong'
            ten_sai = ['đồng vị', 'kề bù', 'đối đỉnh', 'trong cùng phía']
        else:
            mo_ta = 'nằm ở miền trong của hai đường thẳng $%s, %s$ và nằm ở cùng một phía đối với đường thẳng $%s$' % (d2, d3, d1)
            ten_dung = 'trong cùng phía'
            ten_sai = ['đồng vị', 'kề bù', 'đối đỉnh', 'so le trong']
            
        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (1.5,2);\n'
            '\\coordinate (B) at (2.2,0);\n'
            '\\draw[line width=1pt] (-0.5,1.8)--(3.8,2.2) node[above] {$%s$};\n'
            '\\draw[line width=1pt] (-0.5,0.2)--(3.8,-0.2) node[below] {$%s$};\n'
            '\\draw[line width=1pt] (1.0,3.2)--(2.7,-1.2) node[right] {$%s$};\n'
            '\\fill (A) circle (1pt) node[above right] {$%s$};\n'
            '\\fill (B) circle (1pt) node[below left] {$%s$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        ) % (d2, d3, d1, A_pt, B_pt)
        
        du = ['hai góc %s' % ten_dung]
        da = random.choice(du)
        s = ['hai góc %s' % x for x in ten_sai]
        das1 = random.choice(s); s.remove(das1)
        das2 = random.choice(s); s.remove(das2)
        das3 = random.choice(s)
        
        noidungcauhoi = (
            '''Đường thẳng $%s$ cắt hai đường thẳng $%s$ và $%s$ lần lượt tại $%s$ và $%s$ như hình vẽ. Cặp góc (gồm một góc đỉnh $%s$ và một góc đỉnh $%s$) %s được gọi là\\
%s'''
        ) % (d1, d2, d3, A_pt, B_pt, A_pt, B_pt, mo_ta, hinh_ve)
        
        da_d = ('\\True ' + str(da))
        da_s1 = str(das1)
        da_s2 = str(das2)
        da_s3 = str(das3)
        
        list_1 = [da_d, da_s1, da_s2, da_s3]
        random.shuffle(list_1)
        
        loigiai = (
            '''Theo định nghĩa về các góc tạo bởi một đường thẳng cắt hai đường thẳng:\\
- Hai góc nằm ở miền trong của hai đường thẳng $%s, %s$ và về hai phía khác nhau của đường thẳng $%s$ là hai góc so le trong.\\
- Hai góc nằm ở cùng một phía đối với đường thẳng $%s$ và ở vị trí tương ứng đối với hai đường thẳng $%s, %s$ là hai góc đồng vị.\\
- Hai góc nằm ở miền trong của hai đường thẳng $%s, %s$ và cùng một phía đối với đường thẳng $%s$ là hai góc trong cùng phía.\\
Do đó, cặp góc nêu trong đề bài được gọi là hai góc %s.'''
        ) % (d2, d3, d1, d1, d2, d3, d2, d3, d1, ten_dung)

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
