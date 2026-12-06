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
# Bổ sung các widget và core cho Splash Screen
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar  # <-- BỔ SUNG 2 CÁI NÀY
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal  # <-- BỔ SUNG QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea  # <-- Thêm mục này vào đây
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
### CÔNG CỤ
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
from mpl_toolkits.mplot3d import Axes3D  # Cần cho 3D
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

def bt_dang19_p1_b1_c3_hh7(self):
    # Dạng 19: Tính góc tạo bởi hai tia phân giác của hai góc kề bù
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        bo = random.choice([
            ('O', 'x', 'y', 'z', 'm', 'n'),
            ('A', 'a', 'b', 'c', 'p', 'q'),
            ('I', 'u', 'v', 't', 'h', 'k')
        ])
        dinh, l1, l2, l3, p1, p2 = bo
        goc_ve = random.choice([60, 70, 80, 110])
        
        tikz_hinh = ('''\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (O) at (0,0);
\\coordinate (A) at (2.5,0);
\\coordinate (B) at (-2.5,0);
\\coordinate (C) at (%s:2.2);
\\coordinate (M) at (%s:2.2);
\\coordinate (N) at (%s:2.2);
\\draw[line width=1pt] (B)--(A) (O)--(C) (O)--(M) (O)--(N);
\\fill (O) circle (1pt) node[below] {$%s$};
\\node[below] at (A) {$%s$};
\\node[below] at (B) {$%s$};
\\node[above] at (C) {$%s$};
\\node[above right] at (M) {$%s$};
\\node[above left] at (N) {$%s$};
\\end{tikzpicture}
\\end{center}''' % (goc_ve, goc_ve/2, (goc_ve + 180)/2, dinh, l1, l3, l2, p1, p2))
        
        du = ['$90^{\\circ}$']
        da = random.choice(du)
        s = [
            '$60^{\\circ}$',
            '$120^{\\circ}$',
            '$180^{\\circ}$',
            '$45^{\\circ}$'
        ]
        das1 = random.choice(s)
        s.remove(das1)
        das2 = random.choice(s)
        s.remove(das2)
        das3 = random.choice(s)
        
        noidungcauhoi = ('''Cho hai góc kề bù $\\widehat{%s%s%s}$ và $\\widehat{%s%s%s}$. Gọi $%s%s$ và $%s%s$ lần lượt là tia phân giác của $\\widehat{%s%s%s}$ và $\\widehat{%s%s%s}$ (như hình vẽ). Số đo của $\\widehat{%s%s%s}$ luôn bằng
%s''' % (l1, dinh, l2, l2, dinh, l3, dinh, p1, dinh, p2, l1, dinh, l2, l2, dinh, l3, p1, dinh, p2, tikz_hinh))
        
        da_d = ('\\True ' + str(da))
        da_s1 = str(das1)
        da_s2 = str(das2)
        da_s3 = str(das3)
        
        list_1 = [da_d, da_s1, da_s2, da_s3]
        random.shuffle(list_1)
        
        loigiai = ('''Vì $%s%s$ là tia phân giác của $\\widehat{%s%s%s}$ nên $\\widehat{%s%s%s} = \\frac{1}{2}\\widehat{%s%s%s}$.\\\\
Vì $%s%s$ là tia phân giác của $\\widehat{%s%s%s}$ nên $\\widehat{%s%s%s} = \\frac{1}{2}\\widehat{%s%s%s}$.\\\\
Vì tia $%s%s$ nằm giữa hai tia $%s%s$ và $%s%s$ nên ta có:
$$\\widehat{%s%s%s} = \\widehat{%s%s%s} + \\widehat{%s%s%s} = \\frac{1}{2}(\\widehat{%s%s%s} + \\widehat{%s%s%s}) = \\frac{1}{2} \\cdot 180^{\\circ} = 90^{\\circ}.$$'''
                   % (dinh, p1, l1, dinh, l2, p1, dinh, l2, l1, dinh, l2,
                      dinh, p2, l2, dinh, l3, l2, dinh, p2, l2, dinh, l3,
                      dinh, l2, dinh, p1, dinh, p2,
                      p1, dinh, p2, p1, dinh, l2, l2, dinh, p2, l1, dinh, l2, l2, dinh, l3))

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
