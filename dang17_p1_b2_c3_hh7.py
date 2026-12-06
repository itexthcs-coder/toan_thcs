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

def bt_dang17_p1_b2_c3_hh7(self):
    # Dạng 17: Suy luận cặp đường thẳng song song trong hình vẽ kết hợp (Ví dụ Luyện tập chung - H.3.27)
    lisdang = ['1']
    dang = random.choice(lisdang)

    if dang == '1':
        alpha = random.choice([35, 40, 45, 50, 55, 60])
        A_pt, B_pt, C_pt, D_pt, M_pt, N_pt = random.choice([
            ('A', 'B', 'C', 'D', 'M', 'N'),
            ('P', 'Q', 'R', 'S', 'E', 'F')
        ])
        
        # Dùng \centering thay vì \begin{center} để tránh lỗi nhóm trong minipage/ex
        # Khai báo trực tiếp tọa độ trung điểm M(0.75, 1.4) và N(2.85, 1.4) để không bị lỗi nếu thiếu \usetikzlibrary{calc}
        hinh_ve = (
            '{\\begin{center} \n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (D) at (0,0);\n'
            '\\coordinate (C) at (4.2,0);\n'
            '\\coordinate (A) at (1.5,2.8);\n'
            '\\coordinate (B) at (4.5,2.8);\n'
            '\\coordinate (M) at (0.75,1.4);\n'
            '\\coordinate (N) at (2.85,1.4);\n'
            '\\draw[line width=1pt] (B)--(A)--(D)--(C)--(A);\n'
            '\\draw[line width=1pt] (M)--(N);\n'
            '\\fill (A) circle (1pt) node[above left] {$%s$};\n'
            '\\fill (B) circle (1pt) node[above right] {$%s$};\n'
            '\\fill (C) circle (1pt) node[below right] {$%s$};\n'
            '\\fill (D) circle (1pt) node[below left] {$%s$};\n'
            '\\fill (M) circle (1pt) node[left] {$%s$};\n'
            '\\fill (N) circle (1pt) node[above right] {$%s$};\n'
            '\\node at (2.15,2.52) {$%s^\\circ$};\n'
            '\\node at (2.40,1.62) {$%s^\\circ$};\n'
            '\\node at (3.25,0.25) {$%s^\\circ$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}}'
        ) % (A_pt, B_pt, C_pt, D_pt, M_pt, N_pt, alpha, alpha, alpha)
        
        du = ['$%s%s // %s%s$ và $%s%s // %s%s$' % (A_pt, B_pt, C_pt, D_pt, M_pt, N_pt, C_pt, D_pt)]
        da = random.choice(du)
        
        s = [
            '$%s%s // %s%s$ và $%s%s // %s%s$' % (A_pt, D_pt, A_pt, C_pt, M_pt, N_pt, C_pt, D_pt),
            '$%s%s // %s%s$ và $%s%s // %s%s$' % (A_pt, B_pt, A_pt, D_pt, M_pt, N_pt, A_pt, C_pt),
            '$%s%s \\perp %s%s$ và $%s%s // %s%s$' % (A_pt, B_pt, C_pt, D_pt, M_pt, N_pt, C_pt, D_pt),
            'Chỉ có $%s%s // %s%s$, còn $%s%s$ cắt $%s%s$' % (A_pt, B_pt, C_pt, D_pt, M_pt, N_pt, C_pt, D_pt)
        ]
        das1 = random.choice(s); s.remove(das1)
        das2 = random.choice(s); s.remove(das2)
        das3 = random.choice(s)
        
        noidungcauhoi = (
            '''Quan sát hình vẽ dưới đây, biết $\\widehat{%s%s%s} = %s^\\circ$, $\\widehat{%s%s%s} = %s^\\circ$ và $\\widehat{%s%s%s} = %s^\\circ$. Khẳng định nào sau đây là đúng?

    %s'''
        ) % (A_pt, N_pt, M_pt, alpha, A_pt, C_pt, D_pt, alpha, B_pt, A_pt, C_pt, alpha, hinh_ve)
        
        da_d = ('\\True ' + str(da))
        da_s1 = str(das1)
        da_s2 = str(das2)
        da_s3 = str(das3)
        
        list_1 = [da_d, da_s1, da_s2, da_s3]
        random.shuffle(list_1)
        
        loigiai = (
            '''Ta có:\\\\
    1) $\\widehat{%s%s%s} = \\widehat{%s%s%s} = %s^\\circ$. Hai góc này ở vị trí so le trong đối với hai đường thẳng $%s%s, %s%s$ và cát tuyến $%s%s$. Do đó $%s%s // %s%s$ (dấu hiệu nhận biết hai đường thẳng song song).\\\\
    2) $\\widehat{%s%s%s} = \\widehat{%s%s%s} = %s^\\circ$. Hai góc này ở vị trí đồng vị đối với hai đường thẳng $%s%s, %s%s$ và cát tuyến $%s%s$. Do đó $%s%s // %s%s$ (dấu hiệu nhận biết hai đường thẳng song song).\\\\
    Vậy $%s%s // %s%s$ và $%s%s // %s%s$.'''
        ) % (
            A_pt, C_pt, D_pt, B_pt, A_pt, C_pt, alpha, A_pt, B_pt, C_pt, D_pt, A_pt, C_pt, A_pt, B_pt, C_pt, D_pt,
            A_pt, N_pt, M_pt, A_pt, C_pt, D_pt, alpha, M_pt, N_pt, C_pt, D_pt, A_pt, C_pt, M_pt, N_pt, C_pt, D_pt,
            A_pt, B_pt, C_pt, D_pt, M_pt, N_pt, C_pt, D_pt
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
            '\\end{ex}\n\\end{minipage} \n\n')
    return content
