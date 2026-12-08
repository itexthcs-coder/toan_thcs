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

def bt_dang9_p1_b3_c5_ds7(self):
    # Dạng 9: Tính độ chênh lệch giữa hai mốc thời gian bất kì
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        # Tạo 4 số thập phân 1 chữ số tăng dần (dùng Decimal để tránh sai số float)
        base = Decimal(str(random.randint(10, 18))) + Decimal('0.5')
        d1 = Decimal(str(random.randint(3, 6))) + Decimal('0.2')
        d2 = Decimal(str(random.randint(3, 6))) + Decimal('0.3')
        d3 = Decimal(str(random.randint(3, 6))) + Decimal('0.4')
        
        v1 = base
        v2 = v1 + d1
        v3 = v2 + d2
        v4 = v3 + d3
        
        diff_14 = v4 - v1
        diff_24 = v4 - v2
        diff_13 = v3 - v1
        sum_14 = v4 + v1
        
        def fmt_vn(dec_val):
            return str(dec_val).replace('.', ',')
            
        y_coords = [round(float(v) / 10.0, 2) for v in [v1, v2, v3, v4]]
        
        tikz_code = ('''\\begin{center}
\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\draw[line width=1pt, ->] (0,0) -- (5.2,0) node[below] {Mốc};
\\draw[line width=1pt, ->] (0,0) -- (0,3.8) node[left] {$x$};
\\coordinate (P1) at (1,%s);
\\coordinate (P2) at (2,%s);
\\coordinate (P3) at (3,%s);
\\coordinate (P4) at (4,%s);
\\draw[line width=1pt] (P1)--(P2)--(P3)--(P4);
\\fill (P1) circle (1pt) node[above] {$%s$};
\\fill (P2) circle (1pt) node[above] {$%s$};
\\fill (P3) circle (1pt) node[above] {$%s$};
\\fill (P4) circle (1pt) node[above] {$%s$};
\\draw[line width=1pt] (1,-0.08) -- (1,0.08) node[below=4pt] {$t_1$};
\\draw[line width=1pt] (2,-0.08) -- (2,0.08) node[below=4pt] {$t_2$};
\\draw[line width=1pt] (3,-0.08) -- (3,0.08) node[below=4pt] {$t_3$};
\\draw[line width=1pt] (4,-0.08) -- (4,0.08) node[below=4pt] {$t_4$};
\\end{tikzpicture}
\\end{center}''' % (y_coords[0], y_coords[1], y_coords[2], y_coords[3],
                      fmt_vn(v1), fmt_vn(v2), fmt_vn(v3), fmt_vn(v4)))

        du = ['$%s$ đơn vị' % fmt_vn(diff_14)]
        da = random.choice(du)
        s = [
            '$%s$ đơn vị' % fmt_vn(diff_24),
            '$%s$ đơn vị' % fmt_vn(diff_13),
            '$%s$ đơn vị' % fmt_vn(sum_14)
        ]
        das1 = random.choice(s)
        s.remove(das1)
        das2 = random.choice(s)
        s.remove(das2)
        das3 = random.choice(s)
        
        noidungcauhoi = ('''Biểu đồ đoạn thẳng dưới đây biểu diễn giá trị của biến $x$ qua các mốc $t_1, t_2, t_3, t_4$:%s Từ mốc $t_1$ đến mốc $t_4$, giá trị của biến $x$ đã tăng thêm bao nhiêu đơn vị?''' % tikz_code)
        
        da_d = ('\\True ' + str(da))
        da_s1 = str(das1)
        da_s2 = str(das2)
        da_s3 = str(das3)
        
        list_1 = [da_d, da_s1, da_s2, da_s3]
        random.shuffle(list_1)
        
        loigiai = ('''Quan sát biểu đồ đoạn thẳng:\\\\
- Tại mốc $t_1$, giá trị của biến $x$ là $%s$.\\\\
- Tại mốc $t_4$, giá trị của biến $x$ là $%s$.\\\\
Từ mốc $t_1$ đến mốc $t_4$, giá trị của biến $x$ đã tăng thêm:\\\\
$%s - %s = %s$ (đơn vị).''' % (
            fmt_vn(v1), fmt_vn(v4), fmt_vn(v4), fmt_vn(v1), fmt_vn(diff_14)
        ))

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
