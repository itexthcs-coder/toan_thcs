# -*- coding: utf-8 -*-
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
from sympy.abc import x, y, z, t
from math import degrees
import openpyxl
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font
from openpyxl.utils import get_column_letter
from sympy import simplify, collect
from itertools import combinations
import itertools
from PyQt5.QtCore import QSettings
import time
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea
)
from PyQt5.QtGui import QPainter, QColor, QPen
from PyQt5.QtCore import Qt, QPropertyAnimation, pyqtProperty
from functools import wraps
from nacl.signing import VerifyKey
from nacl.encoding import HexEncoder
from nacl.exceptions import BadSignatureError
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from mpl_toolkits.mplot3d import Axes3D

def bt_dang3_p4_b2_c3_hh7(self):
    # Dạng 3: Tìm tham số x để hai đường thẳng song song
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        x_val = random.choice([15, 20, 25, 30, 35])
        k1 = random.choice([2, 3, 4])
        k2 = k1 + random.choice([1, 2])
        b1 = random.choice([10, 15, 20, 25])
        ang_val = k1 * x_val + b1
        b2 = k2 * x_val - ang_val
        
        noidungcauhoi = ('''Cho đường thẳng $c$ cắt hai đường thẳng phân biệt $a$ và $b$ lần lượt tại $M$ và $N$. Biết góc so le trong thứ nhất có số đo là $(%sx + %s)^{\\circ}$ và góc so le trong thứ hai có số đo là $(%sx - %s)^{\\circ}$. Tìm giá trị của $x$ để hai đường thẳng $a$ và $b$ song song với nhau.\\\\
\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (M) at (2.2,2.5);
\\coordinate (N) at (3.3,0.8);
\\draw[line width=1pt] (0,2.5)--(5.5,2.5) node[right] {$a$};
\\draw[line width=1pt] (0,0.8)--(5.5,0.8) node[right] {$b$};
\\draw[line width=1pt] (1.6,3.4)--(3.9,0) node[right] {$c$};
\\fill (M) circle (1pt) node[above right] {$M$};
\\fill (N) circle (1pt) node[below left] {$N$};
\\end{tikzpicture}
\\end{center}''' % (k1, b1, k2, b2))
        
        diff_k = k2 - k1
        sum_b = b1 + b2
        
        loigiai = ('''Để đường thẳng $a$ song song với đường thẳng $b$ ($a // b$) thì theo dấu hiệu nhận biết hai đường thẳng song song, cặp góc so le trong tạo bởi đường thẳng $c$ cắt hai đường thẳng $a$ và $b$ phải bằng nhau.\\\\
Do đó, ta có phương trình:\\\\
$%sx + %s = %sx - %s$\\\\
$\\Leftrightarrow %sx - %sx = %s + %s$\\\\
$\\Leftrightarrow %sx = %s$\\\\
$\\Leftrightarrow x = \\dfrac{%s}{%s} = %s$.\\\\
Kiểm tra lại điều kiện số đo góc: khi $x = %s$, số đo mỗi góc là $%s \\cdot %s + %s = %s^{\\circ}$ (thỏa mãn $0^{\\circ} < %s^{\\circ} < 180^{\\circ}$).\\\\
Vậy $x = %s$ thì hai đường thẳng $a$ và $b$ song song với nhau.'''
                   % (k1, b1, k2, b2, k2, k1, b1, b2, diff_k, sum_b, sum_b, diff_k, x_val, x_val, k1, x_val, b1, ang_val, ang_val, x_val))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
