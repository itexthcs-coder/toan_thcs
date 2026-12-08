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

def bt_dang18_p1_b3_c5_ds7(self):
    # Dạng 18: So sánh hai bộ dữ liệu tại cùng một mốc trên biểu đồ kép
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        chenh = random.randint(6, 12)
        idx_dung = random.randint(0, 3)
        
        x_vals = [random.randint(24, 38) for _ in range(4)]
        y_vals = []
        for i in range(4):
            if i == idx_dung:
                y_vals.append(x_vals[i] - chenh)
            else:
                # Đảm bảo x_vals[i] - y_vals[i] != chenh
                cand = random.randint(20, 42)
                while x_vals[i] - cand == chenh or cand == x_vals[i]:
                    cand = random.randint(20, 42)
                y_vals.append(cand)
                
        n_dung = idx_dung + 1
        
        yx = [round(v / 14.0, 2) for v in x_vals]
        yy = [round(v / 14.0, 2) for v in y_vals]
        
        tikz_code = ('''\\begin{center}
\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\draw[line width=1pt, ->] (0,0) -- (5,0) node[below] {$n$};
\\draw[line width=1pt, ->] (0,0) -- (0,3.6) node[left] {Giá trị};
\\coordinate (X1) at (1,%s);
\\coordinate (X2) at (2,%s);
\\coordinate (X3) at (3,%s);
\\coordinate (X4) at (4,%s);
\\draw[line width=1pt] (X1)--(X2)--(X3)--(X4);
\\fill (X1) circle (1pt) node[above] {$%s$};
\\fill (X2) circle (1pt) node[above] {$%s$};
\\fill (X3) circle (1pt) node[above] {$%s$};
\\fill (X4) circle (1pt) node[above] {$%s$};
\\coordinate (Y1) at (1,%s);
\\coordinate (Y2) at (2,%s);
\\coordinate (Y3) at (3,%s);
\\coordinate (Y4) at (4,%s);
\\draw[line width=1pt, dashed] (Y1)--(Y2)--(Y3)--(Y4);
\\fill (Y1) circle (1pt) node[below] {$%s$};
\\fill (Y2) circle (1pt) node[below] {$%s$};
\\fill (Y3) circle (1pt) node[below] {$%s$};
\\fill (Y4) circle (1pt) node[below] {$%s$};
\\foreach \\x in {1,2,3,4} {
    \\draw[line width=1pt] (\\x,-0.08) -- (\\x,0.08) node[below=4pt] {$\\x$};
}
\\draw[line width=1pt] (4.7,2.8) -- (5.3,2.8) node[right] {$(X_n)$};
\\draw[line width=1pt, dashed] (4.7,2.2) -- (5.3,2.2) node[right] {$(Y_n)$};
\\end{tikzpicture}
\\end{center}''' % (
            yx[0], yx[1], yx[2], yx[3], x_vals[0], x_vals[1], x_vals[2], x_vals[3],
            yy[0], yy[1], yy[2], yy[3], y_vals[0], y_vals[1], y_vals[2], y_vals[3]
        ))

        du = ['$n = %s$' % n_dung]
        da = random.choice(du)
        s = ['$n = %s$' % (i + 1) for i in range(4) if i != idx_dung]
        das1 = random.choice(s)
        s.remove(das1)
        das2 = random.choice(s)
        s.remove(das2)
        das3 = random.choice(s)
        
        noidungcauhoi = ('''Trên cùng một biểu đồ đoạn thẳng biểu diễn hai dãy số $(X_n)$ (nét liền) và $(Y_n)$ (nét đứt) với $n \\in \\{1; 2; 3; 4\\}$ như hình vẽ:%s Tại mốc $n$ nào thì giá trị của $X_n$ lớn hơn $Y_n$ một lượng bằng $%s$ đơn vị?''' % (
            tikz_code, chenh
        ))
        
        da_d = ('\\True ' + str(da))
        da_s1 = str(das1)
        da_s2 = str(das2)
        da_s3 = str(das3)
        
        list_1 = [da_d, da_s1, da_s2, da_s3]
        random.shuffle(list_1)
        
        loigiai = ('''Ta tính hiệu $X_n - Y_n$ tại từng mốc $n$:\\\\
- Tại $n = 1$: $X_1 - Y_1 = %s - %s = %s$.\\\\
- Tại $n = 2$: $X_2 - Y_2 = %s - %s = %s$.\\\\
- Tại $n = 3$: $X_3 - Y_3 = %s - %s = %s$.\\\\
- Tại $n = 4$: $X_4 - Y_4 = %s - %s = %s$.\\\\
Vậy tại mốc $n = %s$ thì giá trị của $X_n$ lớn hơn $Y_n$ một lượng bằng $%s$ đơn vị.''' % (
            x_vals[0], y_vals[0], x_vals[0] - y_vals[0],
            x_vals[1], y_vals[1], x_vals[1] - y_vals[1],
            x_vals[2], y_vals[2], x_vals[2] - y_vals[2],
            x_vals[3], y_vals[3], x_vals[3] - y_vals[3],
            n_dung, chenh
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
