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
#from PyQt5.QtWebEngineWidgets import QWebEngineView
#from PyQt5.QtCore import QUrl
#from sympy import latex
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

def bt_dang17_p3_b3_c7_ds7(self):
    # Dạng 17: Bài toán thực tế Hình học - Hiệu diện tích hai hình chữ nhật (có hình vẽ TikZ)
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        # Khu đất vuông cạnh x -> mở rộng chiều dài thêm a, thu hẹp chiều rộng đi b (a > b)
        # S1(x) = x^2; S2(x) = (x + a)(x - b) = x^2 + (a - b)x - a*b
        # S1(x) - S2(x) = -(a - b)x + a*b = d_area
        b_sub = random.randint(2, 5)
        diff_ab = random.choice([2, 3, 4])
        a_add = b_sub + diff_ab
        x_ans = random.randint(b_sub + 2, b_sub + 9)
        d_area = a_add * b_sub - diff_ab * x_ans
        
        tikz_str = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\t\\coordinate (A) at (0,0);\n'
            '\t\\coordinate (B) at (3,0);\n'
            '\t\\coordinate (C) at (3,3);\n'
            '\t\\coordinate (D) at (0,3);\n'
            '\t\\coordinate (E) at (4.5,0);\n'
            '\t\\coordinate (F) at (4.5,2);\n'
            '\t\\coordinate (G) at (0,2);\n'
            '\t\\coordinate (H) at (3,2);\n'
            '\t\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
            '\t\\draw[line width=1pt, dashed] (B)--(E)--(F)--(H);\n'
            '\t\\draw[line width=1pt, dashed] (G)--(H);\n'
            '\t\\fill (A) circle (1pt) node[below left] {$A$};\n'
            '\t\\fill (B) circle (1pt) node[below] {$B$};\n'
            '\t\\fill (C) circle (1pt) node[above right] {$C$};\n'
            '\t\\fill (D) circle (1pt) node[above left] {$D$};\n'
            '\t\\fill (E) circle (1pt) node[below right] {$E$};\n'
            '\t\\fill (F) circle (1pt) node[above right] {$F$};\n'
            '\t\\fill (G) circle (1pt) node[left] {$G$};\n'
            '\t\\fill (H) circle (1pt) node[above left] {$H$};\n'
            '\t\\node[below] at (1.5,0) {$x\\text{ m}$};\n'
            '\t\\node[below] at (3.75,0) {$%s\\text{ m}$};\n'
            '\t\\node[left] at (0,2.5) {$%s\\text{ m}$};\n'
            '\t\\node[left] at (0,1) {$x - %s\\text{ m}$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}\n'
        ) % (a_add, b_sub, b_sub)
        
        noidungcauhoi = ('''Một khu đất hình vuông $ABCD$ có cạnh dài $x$ mét ($x > %s$). Người ta mở rộng chiều dài thêm $%s$ mét và thu hẹp chiều rộng đi $%s$ mét để tạo thành mảnh vườn hình chữ nhật $AEFG$ như hình vẽ dưới đây:
%s
Gọi $S_1(x)$ là đa thức biểu thị diện tích khu đất hình vuông $ABCD$ và $S_2(x)$ là đa thức biểu thị diện tích mảnh vườn hình chữ nhật $AEFG$. Biết hiệu diện tích $S_1(x) - S_2(x) = %s\\text{ (m}^2\\text{)}$. Tính độ dài cạnh $x$ (mét) của khu đất ban đầu.'''
                         % (b_sub, a_add, b_sub, tikz_str, d_area))
        
        d_area_sub = '(%s)' % d_area if d_area < 0 else str(d_area)
        prod_ab = a_add * b_sub
        loigiai = ('''Ta biểu diễn diện tích của hai hình theo biến $x$:\\\\
- Diện tích khu đất hình vuông $ABCD$ ban đầu là: $S_1(x) = x^2\\text{ (m}^2\\text{)}$.\\\\
- Mảnh vườn hình chữ nhật $AEFG$ mới có chiều dài là $x + %s$ (m) và chiều rộng là $x - %s$ (m), nên diện tích là:\\\\
$S_2(x) = (x + %s)(x - %s) = x^2 - %sx + %sx - %s = x^2 + %sx - %s\\text{ (m}^2\\text{)}$.\\\\
Hiệu diện tích giữa khu đất ban đầu và mảnh vườn mới là:\\\\
$S_1(x) - S_2(x) = x^2 - (x^2 + %sx - %s) = x^2 - x^2 - %sx + %s = -%sx + %s$.\\\\
Theo đề bài, $S_1(x) - S_2(x) = %s$ nên ta có:\\\\
$-%sx + %s = %s \\Leftrightarrow %sx = %s - %s = %s \\Leftrightarrow x = %s$ (thỏa mãn $x > %s$).\\\\
Vậy độ dài cạnh của khu đất hình vuông ban đầu là $x = %s\\text{ m}$.'''
                   % (a_add, b_sub,
                      a_add, b_sub, b_sub, a_add, prod_ab, diff_ab, prod_ab,
                      diff_ab, prod_ab, diff_ab, prod_ab, diff_ab, prod_ab,
                      d_area,
                      diff_ab, prod_ab, d_area, diff_ab, prod_ab, d_area_sub, prod_ab - d_area, x_ans, b_sub,
                      x_ans))
        
        dapan = '\\shortans[0]{$%s$}\n' % str(x_ans)

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
