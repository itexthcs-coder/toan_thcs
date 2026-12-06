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

def bt_dang1_p1_b2_c3_hh7(self):
    # Dạng 1: Nhận diện số lượng cặp góc đặc biệt khi một đường thẳng cắt hai đường thẳng
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        loai_goc, so_cap_dung, giai_thich_loai = random.choice([
            ('so le trong', 2, 'Khi một đường thẳng cắt hai đường thẳng phân biệt, trong các góc tạo thành có $2$ cặp góc so le trong'),
            ('đồng vị', 4, 'Khi một đường thẳng cắt hai đường thẳng phân biệt, trong các góc tạo thành có $4$ cặp góc đồng vị'),
            ('trong cùng phía', 2, 'Khi một đường thẳng cắt hai đường thẳng phân biệt, trong các góc tạo thành có $2$ cặp góc trong cùng phía')
        ])
        
        d1, d2, d3 = random.choice([
            ('c', 'a', 'b'),
            ('m', 'x', 'y'),
            ('d', 'u', 'v'),
            ('t', 'p', 'q')
        ])
        A_pt, B_pt = random.choice([
            ('A', 'B'),
            ('M', 'N'),
            ('P', 'Q'),
            ('I', 'K')
        ])
        
        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (1.5,2);\n'
            '\\coordinate (B) at (2.2,0);\n'
            '\\draw[line width=1pt] (-0.5,1.7)--(3.8,2.3) node[above] {$%s$};\n'
            '\\draw[line width=1pt] (-0.5,0.3)--(3.8,-0.3) node[below] {$%s$};\n'
            '\\draw[line width=1pt] (1.0,3.2)--(2.7,-1.2) node[right] {$%s$};\n'
            '\\fill (A) circle (1pt) node[above right] {$%s$};\n'
            '\\fill (B) circle (1pt) node[below left] {$%s$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        ) % (d2, d3, d1, A_pt, B_pt)
        
        du = ['$%s$ cặp' % so_cap_dung]
        da = random.choice(du)
        
        cac_so_sai = [x for x in [1, 2, 3, 4, 6, 8] if x != so_cap_dung]
        s = ['$%s$ cặp' % k for k in cac_so_sai]
        das1 = random.choice(s); s.remove(das1)
        das2 = random.choice(s); s.remove(das2)
        das3 = random.choice(s)
        
        noidungcauhoi = (
            '''Cho đường thẳng $%s$ cắt hai đường thẳng phân biệt $%s$ và $%s$ lần lượt tại $%s$ và $%s$ như hình vẽ dưới đây. Trong các góc tạo thành, có bao nhiêu cặp góc %s?\\
%s'''
        ) % (d1, d2, d3, A_pt, B_pt, loai_goc, hinh_ve)
        
        da_d = ('\\True ' + str(da))
        da_s1 = str(das1)
        da_s2 = str(das2)
        da_s3 = str(das3)
        
        list_1 = [da_d, da_s1, da_s2, da_s3]
        random.shuffle(list_1)
        
        bang_tom_tat = (
            '\\begin{center}\n'
            '\\begin{tabular}{|c|c|}\n'
            '\\hline\n'
            '\\textbf{Loại cặp góc} & \\textbf{Số cặp góc tạo thành} \\\\ \\hline\n'
            'Cặp góc so le trong & $2$ cặp \\\\ \\hline\n'
            'Cặp góc đồng vị & $4$ cặp \\\\ \\hline\n'
            'Cặp góc trong cùng phía & $2$ cặp \\\\ \\hline\n'
            '\\end{tabular}\n'
            '\\end{center}'
        )
        
        loigiai = (
            '''Ta có bảng tổng hợp số lượng các cặp góc đặc biệt khi một đường thẳng cắt hai đường thẳng phân biệt:\\
%s\\
Theo tính chất vị trí các góc tạo bởi một đường thẳng cắt hai đường thẳng phân biệt, %s.\\
Vậy có tất cả $%s$ cặp góc %s.'''
        ) % (bang_tom_tat, giai_thich_loai, so_cap_dung, loai_goc)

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
