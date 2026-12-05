# -*- coding: utf-8 -*-
"""
Created on Wed Dec 18 17:27:56 2024

@author: Pham Ngoc Chien
"""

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

def bt_dang11_p4_b3_c2_ds7(self):
    # Dạng 11: Xác định tọa độ điểm trên trục số thực thông qua khoảng cách
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        k = random.choice([2, 3, 5, 7])
        m = random.choice([2, 5])
        # A biểu diễn -sqrt(k), B biểu diễn m*sqrt(k) -> AB = (m+1)*sqrt(k)
        # C nằm giữa A, B sao cho CA = m * CB -> CB = sqrt(k), CA = m*sqrt(k)
        # C biểu diễn (m - 1)*sqrt(k)
        c_coef = m - 1
        c_str = "\\sqrt{%s}" % k if c_coef == 1 else "%s\\sqrt{%s}" % (c_coef, k)
        
        tikz_code = ('''\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (A) at (-1.5,0);
\\coordinate (O) at (0,0);
\\coordinate (C) at (1.5,0);
\\coordinate (B) at (3,0);
\\draw[line width=1pt, ->] (-2.8,0)--(4.5,0) node[below] {$x$};
\\fill (A) circle (1pt) node[above] {$A$} node[below=4pt] {$-\\sqrt{%s}$};
\\fill (O) circle (1pt) node[above] {$O$} node[below=4pt] {$0$};
\\fill (C) circle (1pt) node[above] {$C$};
\\fill (B) circle (1pt) node[above] {$B$} node[below=4pt] {$%s\\sqrt{%s}$};
\\end{tikzpicture}
\\end{center}''' % (k, m, k))
        
        noidungcauhoi = ('''Trên trục số thực, điểm $A$ biểu diễn số $-\\sqrt{%s}$, điểm $B$ biểu diễn số $%s\\sqrt{%s}$ (như hình vẽ minh họa). Tìm số thực được biểu diễn bởi điểm $C$ nằm giữa hai điểm $A$ và $B$ sao cho khoảng cách $CA = %sCB$.
%s'''
                         % (k, m, k, m, tikz_code))
                         
        loigiai = ('''Vì điểm $A$ biểu diễn số âm $-\\sqrt{%s}$ và điểm $B$ biểu diễn số dương $%s\\sqrt{%s}$ nên độ dài đoạn thẳng $AB$ trên trục số là:\\\\
$$AB = |-\\sqrt{%s}| + |%s\\sqrt{%s}| = \\sqrt{%s} + %s\\sqrt{%s} = %s\\sqrt{%s}.$$
Vì điểm $C$ nằm giữa hai điểm $A$ và $B$ nên $CA + CB = AB$.\\\\
Theo đề bài, $CA = %sCB$, thay vào hệ thức trên ta được:\\\\
$$%sCB + CB = %s\\sqrt{%s} \\Leftrightarrow %sCB = %s\\sqrt{%s} \\Leftrightarrow CB = \\sqrt{%s}.$$
Vì $C$ nằm bên trái điểm $B$ một khoảng bằng $\\sqrt{%s}$ nên số thực được biểu diễn bởi điểm $C$ là:\\\\
$$%s\\sqrt{%s} - \\sqrt{%s} = %s.$$
Vậy điểm $C$ biểu diễn số thực $%s$.'''
                   % (k, m, k,
                      k, m, k, k, m, k, m + 1, k,
                      m, m, m + 1, k, m + 1, m + 1, k, k,
                      k, m, k, k, c_str, c_str))
                      
    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' +
               str(noidungcauhoi) +
               '\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
