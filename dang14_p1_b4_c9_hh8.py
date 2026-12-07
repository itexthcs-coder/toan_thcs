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


def bt_dang14_p1_b4_c9_hh8(self):
    # Dạng 14: Chứng minh hai tam giác vuông đồng dạng nhờ hai góc đối đỉnh
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        oa = random.choice([3, 4, 5, 6])
        oc = random.choice([2, 3, 4, 5])
        while oa == oc:
            oc = random.choice([2, 3, 4, 5])
        k = random.choice([2, 3])
        ob = oa * k
        od = oc * k
        
        da_dung = '$%s\\text{ cm}$' % od
        s_vals = [oc + (ob - oa), od + 2, od - 1, oa + oc, ob + oc, od + 4]
        s_vals = list(set([v for v in s_vals if v != od and v > 0]))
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
\\coordinate (O) at (2,1.5);
\\coordinate (C) at (0.5,1.5);
\\coordinate (A) at (0.5,2.7);
\\coordinate (D) at (4.5,1.5);
\\coordinate (B) at (4.5,-0.5);
\\draw[line width=1pt] (A)--(B) (C)--(D) (A)--(C) (B)--(D);
\\draw[line width=1pt] (0.5,1.72)--(0.72,1.72)--(0.72,1.5);
\\draw[line width=1pt] (4.5,1.28)--(4.28,1.28)--(4.28,1.5);
\\fill (O) circle (1pt) node[above right] {$O$};
\\fill (A) circle (1pt) node[above left] {$A$};
\\fill (C) circle (1pt) node[below left] {$C$};
\\fill (D) circle (1pt) node[above right] {$D$};
\\fill (B) circle (1pt) node[below right] {$B$};
\\end{tikzpicture}
\\end{center}'''
        
        noidungcauhoi = ('''Cho hai đoạn thẳng $AB$ và $CD$ cắt nhau tại $O$ sao cho $\\widehat{ACO} = \\widehat{BDO} = 90^\\circ$. Biết $OA = %s\\text{ cm}, OB = %s\\text{ cm}, OC = %s\\text{ cm}$. Độ dài đoạn thẳng $OD$ bằng
%s''' % (oa, ob, oc, hinh_tikz))
        
        da_d = ('\\True ' + str(da))
        da_s1 = str(das1)
        da_s2 = str(das2)
        da_s3 = str(das3)
        list_1 = [da_d, da_s1, da_s2, da_s3]
        random.shuffle(list_1)
        
        loigiai = ('''Xét $\\triangle ACO$ vuông tại $C$ và $\\triangle BDO$ vuông tại $D$ có:\\
$$\\widehat{AOC} = \\widehat{BOD} \\text{ (hai góc đối đỉnh)}.$$\\
Suy ra $\\triangle ACO \\backsim \\triangle BDO$ (một cặp góc nhọn bằng nhau).\\
Do đó ta có tỉ lệ thức:\\
$$\\frac{OA}{OB} = \\frac{OC}{OD} \\Rightarrow \\frac{%s}{%s} = \\frac{%s}{OD}.$$\\
Suy ra $OD = \\frac{%s \\cdot %s}{%s} = %s\\text{ (cm)}$.'''
                   % (oa, ob, oc, ob, oc, oa, od))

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
