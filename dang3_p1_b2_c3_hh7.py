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

def bt_dang3_p1_b2_c3_hh7(self):
    # Dạng 3: Nhận diện cặp góc so le trong qua hình vẽ và kí hiệu góc
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        P_pt, Q_pt = random.choice([
            ('P', 'Q'),
            ('A', 'B'),
            ('M', 'N'),
            ('I', 'K')
        ])
        x_lbl, y_lbl, u_lbl, v_lbl, m_lbl, n_lbl = random.choice([
            ('x', 'y', 'u', 'v', 'm', 'n'),
            ('a', 'b', 'c', 'd', 'e', 'f')
        ])
        
        # Các cặp góc so le trong chuẩn trên hình:
        # P nằm trên (xy), Q nằm dưới (uv), đường cắt mn đi từ trên phải (m) xuống dưới trái (n)
        # Tại P: trên-trái (xPm), trên-phải (yPm), dưới-trái (xPQ), dưới-phải (yPQ)
        # Tại Q: trên-trái (uQP), trên-phải (vQP), dưới-trái (uQn), dưới-phải (vQn)
        cap_chon = random.choice([
            ('\\widehat{%s%s%s}' % (x_lbl, P_pt, Q_pt),
             '\\widehat{%s%s%s}' % (v_lbl, Q_pt, P_pt),
             ['\\widehat{%s%s%s}' % (u_lbl, Q_pt, P_pt),
              '\\widehat{%s%s%s}' % (v_lbl, Q_pt, n_lbl),
              '\\widehat{%s%s%s}' % (y_lbl, P_pt, m_lbl),
              '\\widehat{%s%s%s}' % (u_lbl, Q_pt, n_lbl)]),
            ('\\widehat{%s%s%s}' % (y_lbl, P_pt, Q_pt),
             '\\widehat{%s%s%s}' % (u_lbl, Q_pt, P_pt),
             ['\\widehat{%s%s%s}' % (v_lbl, Q_pt, P_pt),
              '\\widehat{%s%s%s}' % (u_lbl, Q_pt, n_lbl),
              '\\widehat{%s%s%s}' % (x_lbl, P_pt, m_lbl),
              '\\widehat{%s%s%s}' % (v_lbl, Q_pt, n_lbl)])
        ])
        goc_hoi, goc_dung, ds_sai = cap_chon
        
        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (P) at (2.2,2.2);\n'
            '\\coordinate (Q) at (1.5,0.5);\n'
            '\\draw[line width=1pt] (-0.5,2.6) node[left] {$%s$} -- (4.5,1.8) node[right] {$%s$};\n'
            '\\draw[line width=1pt] (-0.5,0.2) node[left] {$%s$} -- (4.5,0.8) node[right] {$%s$};\n'
            '\\draw[line width=1pt] (1.1,-0.4) node[below] {$%s$} -- (2.6,3.1) node[above] {$%s$};\n'
            '\\fill (P) circle (1pt) node[above left] {$%s$};\n'
            '\\fill (Q) circle (1pt) node[above left] {$%s$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        ) % (x_lbl, y_lbl, u_lbl, v_lbl, n_lbl, m_lbl, P_pt, Q_pt)
        
        du = ['$%s$' % goc_dung]
        da = random.choice(du)
        s = ['$%s$' % x for x in ds_sai]
        das1 = random.choice(s); s.remove(das1)
        das2 = random.choice(s); s.remove(das2)
        das3 = random.choice(s)
        
        noidungcauhoi = (
            '''Cho đường thẳng $%s%s$ cắt hai đường thẳng $%s%s$ và $%s%s$ lần lượt tại hai điểm $%s$ và $%s$ như hình vẽ dưới đây. Góc nào sau đây ở vị trí so le trong với góc $%s$?\\
%s'''
        ) % (m_lbl, n_lbl, x_lbl, y_lbl, u_lbl, v_lbl, P_pt, Q_pt, goc_hoi, hinh_ve)
        
        da_d = ('\\True ' + str(da))
        da_s1 = str(das1)
        da_s2 = str(das2)
        da_s3 = str(das3)
        
        list_1 = [da_d, da_s1, da_s2, da_s3]
        random.shuffle(list_1)
        
        loigiai = (
            '''Quan sát hình vẽ, đường thẳng $%s%s$ cắt hai đường thẳng $%s%s$ và $%s%s$ lần lượt tại $%s$ và $%s$ tạo thành hai cặp góc so le trong là:\\\\
- Cặp thứ nhất: $\\widehat{%s%s%s}$ và $\\widehat{%s%s%s}$.\\\\
- Cặp thứ hai: $\\widehat{%s%s%s}$ và $\\widehat{%s%s%s}$.\\\\
Vậy góc ở vị trí so le trong với góc $%s$ là góc $%s$.'''
        ) % (
            m_lbl, n_lbl, x_lbl, y_lbl, u_lbl, v_lbl, P_pt, Q_pt,
            x_lbl, P_pt, Q_pt, v_lbl, Q_pt, P_pt,
            y_lbl, P_pt, Q_pt, u_lbl, Q_pt, P_pt,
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
