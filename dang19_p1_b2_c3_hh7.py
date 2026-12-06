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

def bt_dang19_p1_b2_c3_hh7(self):
    # Dạng 19: Phân tích cơ sở toán học của cách vẽ hai đường thẳng song song bằng êke (Thực hành 1)
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        goc_ve = random.choice([60, 30])
        A_pt, B_pt = random.choice([
            ('A', 'B'),
            ('M', 'N'),
            ('P', 'Q')
        ])
        d_a, d_b, d_c = random.choice([
            ('a', 'b', 'c'),
            ('x', 'y', 'z')
        ])
        
        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (B) at (1.5,0.4);\n'
            '\\coordinate (A) at (2.4,2.0);\n'
            '\\draw[line width=1pt] (-0.3,0.4)--(4.2,0.4) node[right] {$%s$};\n'
            '\\draw[line width=1pt] (-0.3,2.0)--(4.2,2.0) node[right] {$%s$};\n'
            '\\draw[line width=1pt] (1.1,-0.3)--(2.8,2.7) node[above] {$%s$};\n'
            '\\fill (A) circle (1pt) node[above left] {$%s$};\n'
            '\\fill (B) circle (1pt) node[below right] {$%s$};\n'
            '\\node at (1.05,0.68) {$%s^\\circ$};\n'
            '\\node at (1.95,2.28) {$%s^\\circ$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        ) % (d_a, d_b, d_c, A_pt, B_pt, goc_ve, goc_ve)
        
        du = ['Tạo ra một cặp góc đồng vị cùng bằng $%s^\\circ$' % goc_ve]
        da = random.choice(du)
        
        s = [
            'Tạo ra một cặp góc đối đỉnh cùng bằng $%s^\\circ$' % goc_ve,
            'Tạo ra hai đường thẳng cùng vuông góc với đường thẳng $%s$' % d_c,
            'Tạo ra một cặp góc kề bù có tổng bằng $%s^\\circ$' % (2 * goc_ve),
            'Tạo ra hai đoạn thẳng $%s%s$ và $%s$ có độ dài bằng nhau' % (A_pt, B_pt, d_a)
        ]
        das1 = random.choice(s); s.remove(das1)
        das2 = random.choice(s); s.remove(das2)
        das3 = random.choice(s)
        
        noidungcauhoi = (
            '''Cho đường thẳng $%s$ và điểm $%s$ nằm ngoài đường thẳng $%s$. Để vẽ đường thẳng $%s$ đi qua $%s$ và song song với $%s$, ta dùng góc nhọn $%s^\\circ$ của êke vẽ đường thẳng $%s$ cắt $%s$ tại $%s$ và đi qua $%s$, sau đó trượt êke dọc theo đường thẳng $%s$ đến điểm $%s$ để vẽ đường thẳng $%s$ như hình vẽ dưới đây. Cơ sở toán học khẳng định $%s // %s$ trong cách vẽ này là\\
%s'''
        ) % (d_a, A_pt, d_a, d_b, A_pt, d_a, goc_ve, d_c, d_a, B_pt, A_pt, d_c, A_pt, d_b, d_a, d_b, hinh_ve)
        
        da_d = ('\\True ' + str(da))
        da_s1 = str(das1)
        da_s2 = str(das2)
        da_s3 = str(das3)
        
        list_1 = [da_d, da_s1, da_s2, da_s3]
        random.shuffle(list_1)
        
        loigiai = (
            '''Khi trượt êke dọc theo đường thẳng $%s$ và giữ nguyên góc nhọn $%s^\\circ$ của êke, ta đã vẽ được đường thẳng $%s$ cắt $%s$ tại $%s$ sao cho góc tạo bởi $%s$ và $%s$ bằng với góc tạo bởi $%s$ và $%s$ (cùng bằng $%s^\\circ$).\\
Hai góc này ở vị trí đồng vị đối với hai đường thẳng $%s, %s$ và cát tuyến $%s$.\\
Theo dấu hiệu nhận biết hai đường thẳng song song, ta kết luận được $%s // %s$.'''
        ) % (d_c, goc_ve, d_b, d_c, A_pt, d_b, d_c, d_a, d_c, goc_ve, d_a, d_b, d_c, d_a, d_b)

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
