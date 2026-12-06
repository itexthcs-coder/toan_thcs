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

def bt_dang18_p1_b1_c3_hh7(self):
    # Dạng 18: Kết hợp hai góc kề bù và tia phân giác của một góc
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        nua_g2 = random.randint(25, 70)
        g2 = 2 * nua_g2
        g1 = 180 - g2
        bo = random.choice([
            ('O', 'm', 'n', 'p', 't'),
            ('O', 'x', 'y', 'z', 't'),
            ('A', 'a', 'b', 'c', 'd')
        ])
        dinh, l1, l2, l3, l4 = bo
        
        tikz_hinh = ('''\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (O) at (0,0);
\\coordinate (A) at (2.5,0);
\\coordinate (B) at (-2.5,0);
\\coordinate (C) at (%s:2.2);
\\coordinate (D) at (%s:2.2);
\\draw[line width=1pt] (B)--(A) (O)--(C) (O)--(D);
\\draw[line width=1pt] (0.5,0) arc (0:%s:0.5);
\\node at (%s:0.95) {$%s^{\\circ}$};
\\draw[line width=1pt] (%s:0.45) arc (%s:%s:0.45);
\\draw[line width=1pt] (%s:0.55) arc (%s:180:0.55);
\\fill (O) circle (1pt) node[below] {$%s$};
\\node[below] at (A) {$%s$};
\\node[below] at (B) {$%s$};
\\node[above] at (C) {$%s$};
\\node[above left] at (D) {$%s$};
\\end{tikzpicture}
\\end{center}''' % (g1, g1 + nua_g2, g1, g1/2, g1, g1, g1, g1 + nua_g2, g1 + nua_g2, g1 + nua_g2, dinh, l1, l3, l2, l4))
        
        du = ['$%s^{\\circ}$' % nua_g2]
        da = random.choice(du)
        s = [
            '$%s^{\\circ}$' % g2,
            '$%s^{\\circ}$' % (g1 // 2),
            '$%s^{\\circ}$' % (g1 + nua_g2),
            '$%s^{\\circ}$' % (nua_g2 + 10)
        ]
        das1 = random.choice(s)
        s.remove(das1)
        das2 = random.choice(s)
        s.remove(das2)
        das3 = random.choice(s)
        
        noidungcauhoi = ('''Cho hai góc kề bù $\\widehat{%s%s%s}$ và $\\widehat{%s%s%s}$, biết $\\widehat{%s%s%s} = %s^{\\circ}$. Vẽ tia phân giác $%s%s$ của $\\widehat{%s%s%s}$ (như hình vẽ). Số đo của $\\widehat{%s%s%s}$ bằng
%s''' % (l1, dinh, l2, l2, dinh, l3, l1, dinh, l2, g1, dinh, l4, l2, dinh, l3, l2, dinh, l4, tikz_hinh))
        
        da_d = ('\\True ' + str(da))
        da_s1 = str(das1)
        da_s2 = str(das2)
        da_s3 = str(das3)
        
        list_1 = [da_d, da_s1, da_s2, da_s3]
        random.shuffle(list_1)
        
        loigiai = ('''Vì $\\widehat{%s%s%s}$ và $\\widehat{%s%s%s}$ là hai góc kề bù nên:\\\\
$$\\widehat{%s%s%s} + \\widehat{%s%s%s} = 180^{\\circ} \\Rightarrow \\widehat{%s%s%s} = 180^{\\circ} - %s^{\\circ} = %s^{\\circ}.$$\\\\
Vì tia $%s%s$ là tia phân giác của $\\widehat{%s%s%s}$ nên:\\\\
$$\\widehat{%s%s%s} = \\frac{1}{2}\\widehat{%s%s%s} = \\frac{1}{2} \\cdot %s^{\\circ} = %s^{\\circ}.$$'''
                   % (l1, dinh, l2, l2, dinh, l3, l1, dinh, l2, l2, dinh, l3, l2, dinh, l3, g1, g2,
                      dinh, l4, l2, dinh, l3, l2, dinh, l4, l2, dinh, l3, g2, nua_g2))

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
