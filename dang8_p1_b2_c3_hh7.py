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

def bt_dang8_p1_b2_c3_hh7(self):
    # Dạng 8: Nhận diện cặp góc ở vị trí đặc biệt trong hình tam giác có đường cắt ngang (tương tự Bài 3.6)
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        A_pt, B_pt, C_pt, M_pt, N_pt = random.choice([
            ('A', 'B', 'C', 'M', 'N'),
            ('P', 'Q', 'R', 'E', 'F'),
            ('O', 'X', 'Y', 'H', 'K')
        ])
        
        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (1.5,3.0);\n'
            '\\coordinate (B) at (0,0);\n'
            '\\coordinate (C) at (4.2,0);\n'
            '\\coordinate (M) at ($(A)!0.45!(B)$);\n'
            '\\coordinate (N) at ($(A)!0.45!(C)$);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--cycle;\n'
            '\\draw[line width=1pt] (M)--(N);\n'
            '\\fill (A) circle (1pt) node[above] {$%s$};\n'
            '\\fill (B) circle (1pt) node[below left] {$%s$};\n'
            '\\fill (C) circle (1pt) node[below right] {$%s$};\n'
            '\\fill (M) circle (1pt) node[left] {$%s$};\n'
            '\\fill (N) circle (1pt) node[right] {$%s$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        ) % (A_pt, B_pt, C_pt, M_pt, N_pt)
        
        case_hoi = random.choice([
            ('so le trong', '\\widehat{%s%s%s}' % (M_pt, N_pt, B_pt), '\\widehat{%s%s%s}' % (N_pt, B_pt, C_pt),
             ['\\widehat{%s%s%s}' % (A_pt, M_pt, N_pt), '\\widehat{%s%s%s}' % (A_pt, N_pt, M_pt), '\\widehat{%s%s%s}' % (B_pt, M_pt, N_pt), '\\widehat{%s%s%s}' % (M_pt, C_pt, B_pt)],
             'Xét hai đường thẳng $%s%s$ và $%s%s$ bị cắt bởi đường thẳng $%s%s$, hai góc $\\widehat{%s%s%s}$ và $\\widehat{%s%s%s}$ nằm ở miền trong và về hai phía khác nhau của đường thẳng $%s%s$ nên chúng ở vị trí so le trong.' % (M_pt, N_pt, B_pt, C_pt, B_pt, N_pt, M_pt, N_pt, B_pt, N_pt, B_pt, C_pt, B_pt, N_pt)),
            ('đồng vị', '\\widehat{%s%s%s}' % (A_pt, C_pt, B_pt), '\\widehat{%s%s%s}' % (A_pt, N_pt, M_pt),
             ['\\widehat{%s%s%s}' % (C_pt, N_pt, M_pt), '\\widehat{%s%s%s}' % (A_pt, M_pt, N_pt), '\\widehat{%s%s%s}' % (B_pt, M_pt, N_pt), '\\widehat{%s%s%s}' % (M_pt, N_pt, B_pt)],
             'Xét hai đường thẳng $%s%s$ và $%s%s$ bị cắt bởi đường thẳng $%s%s$, hai góc $\\widehat{%s%s%s}$ và $\\widehat{%s%s%s}$ nằm cùng một phía đối với đường thẳng $%s%s$ và ở vị trí tương ứng đối với hai đường thẳng $%s%s, %s%s$ nên chúng ở vị trí đồng vị.' % (M_pt, N_pt, B_pt, C_pt, A_pt, C_pt, A_pt, C_pt, B_pt, A_pt, N_pt, M_pt, A_pt, C_pt, M_pt, N_pt, B_pt, C_pt)),
            ('trong cùng phía', '\\widehat{%s%s%s}' % (B_pt, M_pt, N_pt), '\\widehat{%s%s%s}' % (M_pt, B_pt, C_pt),
             ['\\widehat{%s%s%s}' % (A_pt, M_pt, N_pt), '\\widehat{%s%s%s}' % (A_pt, N_pt, M_pt), '\\widehat{%s%s%s}' % (C_pt, N_pt, M_pt), '\\widehat{%s%s%s}' % (A_pt, C_pt, B_pt)],
             'Xét hai đường thẳng $%s%s$ và $%s%s$ bị cắt bởi đường thẳng $%s%s$, hai góc $\\widehat{%s%s%s}$ và $\\widehat{%s%s%s}$ nằm ở miền trong và cùng một phía đối với đường thẳng $%s%s$ nên chúng ở vị trí trong cùng phía.' % (M_pt, N_pt, B_pt, C_pt, A_pt, B_pt, B_pt, M_pt, N_pt, M_pt, B_pt, C_pt, A_pt, B_pt))
        ])
        vi_tri_hoi, goc_hoi, goc_dung, ds_sai, giai_thich_ct = case_hoi
        
        du = ['$%s$' % goc_dung]
        da = random.choice(du)
        s = ['$%s$' % x for x in ds_sai]
        das1 = random.choice(s); s.remove(das1)
        das2 = random.choice(s); s.remove(das2)
        das3 = random.choice(s)
        
        noidungcauhoi = (
            '''Quan sát hình vẽ dưới đây (biết đoạn thẳng $%s%s$ nối hai điểm $%s, %s$ lần lượt trên hai cạnh $%s%s, %s%s$ của tam giác $%s%s%s$ và có thêm đoạn thẳng $%s%s$). Góc nào sau đây ở vị trí %s với góc $%s$?
%s'''
        ) % (M_pt, N_pt, M_pt, N_pt, A_pt, B_pt, A_pt, C_pt, A_pt, B_pt, C_pt, B_pt, N_pt, vi_tri_hoi, goc_hoi, hinh_ve.replace('\\draw[line width=1pt] (M)--(N);', '\\draw[line width=1pt] (M)--(N) (B)--(N);'))
        
        da_d = ('\\True ' + str(da))
        da_s1 = str(das1)
        da_s2 = str(das2)
        da_s3 = str(das3)
        
        list_1 = [da_d, da_s1, da_s2, da_s3]
        random.shuffle(list_1)
        
        loigiai = (
            '''%s\\\\
Vậy góc ở vị trí %s với góc $%s$ là góc $%s$.'''
        ) % (giai_thich_ct, vi_tri_hoi, goc_hoi, goc_dung)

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
