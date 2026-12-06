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

def bt_dang20_p1_b2_c3_hh7(self):
    # Dạng 20: Phân tích tính chất hình học sau khi dựng hai tia tạo với đoạn thẳng hai góc so le trong bằng nhau (Bài 3.16)
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        alpha = random.choice([45, 50, 55, 60, 65, 70])
        beta = 180 - alpha
        A_pt, B_pt, x_lbl, y_lbl = random.choice([
            ('A', 'B', 'x', 'y'),
            ('M', 'N', 'u', 'v'),
            ('P', 'Q', 'a', 'b')
        ])
        
        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (1.5,2.2);\n'
            '\\coordinate (B) at (2.5,0.4);\n'
            '\\coordinate (X) at (3.8,2.2);\n'
            '\\coordinate (Y) at (0.2,0.4);\n'
            '\\draw[line width=1pt] (A)--(B);\n'
            '\\draw[line width=1pt] (A)--(X) node[right] {$%s$};\n'
            '\\draw[line width=1pt] (B)--(Y) node[left] {$%s$};\n'
            '\\fill (A) circle (1pt) node[above left] {$%s$};\n'
            '\\fill (B) circle (1pt) node[below right] {$%s$};\n'
            '\\node at (2.15,1.95) {$%s^\\circ$};\n'
            '\\node at (1.85,0.65) {$%s^\\circ$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        ) % (x_lbl, y_lbl, A_pt, B_pt, alpha, alpha)
        
        du = ['Hai đường thẳng chứa hai tia $%s%s$ và $%s%s$ cắt nhau tại một điểm' % (A_pt, x_lbl, B_pt, y_lbl)]
        da = random.choice(du)
        
        s = [
            'Hai góc $\\widehat{%s%s%s}$ và $\\widehat{%s%s%s}$ ở vị trí so le trong' % (x_lbl, A_pt, B_pt, y_lbl, B_pt, A_pt),
            'Đường thẳng chứa tia $%s%s$ song song với đường thẳng chứa tia $%s%s$' % (A_pt, x_lbl, B_pt, y_lbl),
            "Nếu vẽ tia đối $%s%s'$ của tia $%s%s$ thì $\\widehat{%s'%s%s} = %s^\\circ$" % (A_pt, x_lbl, A_pt, x_lbl, x_lbl, A_pt, B_pt, beta),
            'Hai tia $%s%s$ và $%s%s$ nằm về hai phía khác nhau của đường thẳng $%s%s$' % (A_pt, x_lbl, B_pt, y_lbl, A_pt, B_pt)
        ]
        das1 = random.choice(s); s.remove(das1)
        das2 = random.choice(s); s.remove(das2)
        das3 = random.choice(s)
        
        noidungcauhoi = (
            '''Cho đoạn thẳng $%s%s$. Vẽ hai tia $%s%s$ và $%s%s$ nằm về hai phía khác nhau của đường thẳng $%s%s$ sao cho $\\widehat{%s%s%s} = \\widehat{%s%s%s} = %s^\\circ$ như hình vẽ dưới đây. Khẳng định nào sau đây là \\textbf{sai}?\\\\
%s'''
        ) % (A_pt, B_pt, A_pt, x_lbl, B_pt, y_lbl, A_pt, B_pt, x_lbl, A_pt, B_pt, y_lbl, B_pt, A_pt, alpha, hinh_ve)
        
        da_d = ('\\True ' + str(da))
        da_s1 = str(das1)
        da_s2 = str(das2)
        da_s3 = str(das3)
        
        list_1 = [da_d, da_s1, da_s2, da_s3]
        random.shuffle(list_1)
        
        loigiai = (
            '''Xét hai đường thẳng chứa hai tia $%s%s$ và $%s%s$ bị cắt bởi đường thẳng $%s%s$:\\\\
- Hai tia $%s%s$ và $%s%s$ nằm về hai phía khác nhau của đường thẳng $%s%s$ nên hai góc $\\widehat{%s%s%s}$ và $\\widehat{%s%s%s}$ ở vị trí so le trong.\\\\
- Vì $\\widehat{%s%s%s} = \\widehat{%s%s%s} = %s^\\circ$ nên theo dấu hiệu nhận biết hai đường thẳng song song, đường thẳng chứa tia $%s%s$ song song với đường thẳng chứa tia $%s%s$ (do đó chúng không thể cắt nhau).\\\\
- Nếu vẽ tia đối $%s%s'$ của tia $%s%s$ thì $\\widehat{%s'%s%s}$ kề bù với $\\widehat{%s%s%s}$ nên $\\widehat{%s'%s%s} = 180^\\circ - %s^\\circ = %s^\\circ$.\\\\
Vậy khẳng định sai là: "Hai đường thẳng chứa hai tia $%s%s$ và $%s%s$ cắt nhau tại một điểm".'''
        ) % (
            A_pt, x_lbl, B_pt, y_lbl, A_pt, B_pt,
            A_pt, x_lbl, B_pt, y_lbl, A_pt, B_pt, x_lbl, A_pt, B_pt, y_lbl, B_pt, A_pt,
            x_lbl, A_pt, B_pt, y_lbl, B_pt, A_pt, alpha, A_pt, x_lbl, B_pt, y_lbl,
            A_pt, x_lbl, A_pt, x_lbl, x_lbl, A_pt, B_pt, x_lbl, A_pt, B_pt, x_lbl, A_pt, B_pt, alpha, beta,
            A_pt, x_lbl, B_pt, y_lbl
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
