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

def bt_dang12_p1_b4_c3_hh7(self):
    # Dạng 12: Tìm phản ví dụ bác bỏ khẳng định sai
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        bo_goc = random.choice([('x', 'O', 'y', 't'), ('a', 'I', 'b', 'c'), ('u', 'M', 'v', 'z')])
        x_t, o_t, y_t, t_t = bo_goc
        
        du = ['Tia $%s%s$ là tia đối của tia phân giác của góc $%s%s%s$' % (o_t, t_t, x_t, o_t, y_t)]
        da = random.choice(du)
        
        s = [
            'Tia $%s%s$ nằm trong góc $%s%s%s$ và chia góc $%s%s%s$ thành hai phần bằng nhau' % (o_t, t_t, x_t, o_t, y_t, x_t, o_t, y_t),
            'Tia $%s%s$ trùng với tia $%s%s$' % (o_t, t_t, o_t, x_t),
            'Tia $%s%s$ vuông góc với tia $%s%s$' % (o_t, t_t, o_t, x_t)
        ]
        
        das1 = random.choice(s)
        s.remove(das1)
        das2 = random.choice(s)
        s.remove(das2)
        das3 = random.choice(s)
        
        hinh_tikz = ('''\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (O) at (0,0);
\\coordinate (X) at (2.5,1);
\\coordinate (Y) at (2.5,-1);
\\coordinate (M) at (2.5,0);
\\coordinate (T) at (-2.5,0);
\\draw[line width=1pt] (O)--(X) node[right] {$%s$};
\\draw[line width=1pt] (O)--(Y) node[right] {$%s$};
\\draw[line width=1pt, dashed] (O)--(M);
\\draw[line width=1pt] (O)--(T) node[left] {$%s$};
\\fill (O) circle (1pt) node[above] {$%s$};
\\end{tikzpicture}
\\end{center}''' % (x_t, y_t, t_t, o_t))
        
        noidungcauhoi = ('''Cho góc $%s%s%s$ không phải là góc bẹt. Bạn An khẳng định: "Nếu tia $%s%s$ thỏa mãn $\\widehat{%s%s%s} = \\widehat{%s%s%s}$ thì $%s%s$ là tia phân giác của góc $%s%s%s$". %s Trường hợp nào sau đây là một phản ví dụ chứng tỏ khẳng định của An là sai?''' % (x_t, o_t, y_t, o_t, t_t, x_t, o_t, t_t, t_t, o_t, y_t, o_t, t_t, x_t, o_t, y_t, hinh_tikz))
        
        da_d = ('\\True ' + str(da))
        da_s1 = str(das1)
        da_s2 = str(das2)
        da_s3 = str(das3)
        
        list_1 = [da_d, da_s1, da_s2, da_s3]
        random.shuffle(list_1)
        
        loigiai = ('''Tia $%s%s$ là tia phân giác của góc $%s%s%s$ khi thỏa mãn đồng thời hai điều kiện:\\
1. Tia $%s%s$ nằm giữa hai tia $%s%s$ và $%s%s$.\\
2. $\\widehat{%s%s%s} = \\widehat{%s%s%s}$.\\
Khi lấy tia $%s%s$ là tia đối của tia phân giác của góc $%s%s%s$ (như hình vẽ), ta vẫn có $\\widehat{%s%s%s} = \\widehat{%s%s%s}$ (vì cùng kề bù với hai góc bằng nhau), nhưng tia $%s%s$ không nằm giữa hai tia $%s%s$ và $%s%s$ nên $%s%s$ không phải là tia phân giác của góc $%s%s%s$.\\
Do đó, trường hợp tia $%s%s$ là tia đối của tia phân giác của góc $%s%s%s$ là một phản ví dụ bác bỏ khẳng định trên.''' % (o_t, t_t, x_t, o_t, y_t, o_t, t_t, o_t, x_t, o_t, y_t, x_t, o_t, t_t, t_t, o_t, y_t, o_t, t_t, x_t, o_t, y_t, x_t, o_t, t_t, t_t, o_t, y_t, o_t, t_t, o_t, x_t, o_t, y_t, o_t, t_t, x_t, o_t, y_t, o_t, t_t, x_t, o_t, y_t))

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
