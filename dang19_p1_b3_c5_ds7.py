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

def bt_dang19_p1_b3_c5_ds7(self):
    # Dạng 19: Xác định giao điểm (thời điểm bằng nhau) của hai đường biểu diễn
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        # Khoảng cắt nhau có thể là (1..2), (2..3), hoặc (3..4)
        idx_cut = random.choice([0, 1, 2])
        if idx_cut == 0:
            # u: [8, 18, 22, 26], v: [16, 12, 10, 8]
            u_vals = [random.randint(6, 9), random.randint(17, 20), random.randint(22, 25), random.randint(26, 30)]
            v_vals = [random.randint(15, 18), random.randint(11, 14), random.randint(8, 10), random.randint(5, 7)]
        elif idx_cut == 1:
            # u: [6, 10, 22, 28], v: [20, 17, 13, 10]
            u_vals = [random.randint(5, 7), random.randint(9, 12), random.randint(20, 24), random.randint(26, 30)]
            v_vals = [random.randint(21, 24), random.randint(16, 19), random.randint(12, 15), random.randint(8, 11)]
        else:
            # u: [6, 10, 13, 25], v: [24, 21, 18, 14]
            u_vals = [random.randint(5, 7), random.randint(9, 11), random.randint(12, 14), random.randint(23, 27)]
            v_vals = [random.randint(24, 27), random.randint(20, 23), random.randint(17, 19), random.randint(13, 15)]
            
        yu = [round(v / 10.0, 2) for v in u_vals]
        yv = [round(v / 10.0, 2) for v in v_vals]
        
        tikz_code = ('''\\begin{center}
\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\draw[line width=1pt, ->] (0,0) -- (5,0) node[below] {$t$};
\\draw[line width=1pt, ->] (0,0) -- (0,3.4) node[left] {Giá trị};
\\coordinate (U1) at (1,%s);
\\coordinate (U2) at (2,%s);
\\coordinate (U3) at (3,%s);
\\coordinate (U4) at (4,%s);
\\draw[line width=1pt] (U1)--(U2)--(U3)--(U4);
\\fill (U1) circle (1pt) node[above] {$%s$};
\\fill (U2) circle (1pt) node[above] {$%s$};
\\fill (U3) circle (1pt) node[above] {$%s$};
\\fill (U4) circle (1pt) node[above] {$%s$};
\\coordinate (V1) at (1,%s);
\\coordinate (V2) at (2,%s);
\\coordinate (V3) at (3,%s);
\\coordinate (V4) at (4,%s);
\\draw[line width=1pt, dashed] (V1)--(V2)--(V3)--(V4);
\\fill (V1) circle (1pt) node[below] {$%s$};
\\fill (V2) circle (1pt) node[below] {$%s$};
\\fill (V3) circle (1pt) node[below] {$%s$};
\\fill (V4) circle (1pt) node[below] {$%s$};
\\foreach \\x in {1,2,3,4} {
    \\draw[line width=1pt] (\\x,-0.08) -- (\\x,0.08) node[below=4pt] {$\\x$};
}
\\draw[line width=1pt] (4.7,2.6) -- (5.3,2.6) node[right] {$u$};
\\draw[line width=1pt, dashed] (4.7,2.0) -- (5.3,2.0) node[right] {$v$};
\\end{tikzpicture}
\\end{center}''' % (
            yu[0], yu[1], yu[2], yu[3], u_vals[0], u_vals[1], u_vals[2], u_vals[3],
            yv[0], yv[1], yv[2], yv[3], v_vals[0], v_vals[1], v_vals[2], v_vals[3]
        ))

        t_a = idx_cut + 1
        t_b = idx_cut + 2
        
        du = ['Từ $t = %s$ đến $t = %s$' % (t_a, t_b)]
        da = random.choice(du)
        all_intervals = [
            'Từ $t = 1$ đến $t = 2$',
            'Từ $t = 2$ đến $t = 3$',
            'Từ $t = 3$ đến $t = 4$',
            'Không cắt nhau trên toàn bộ biểu đồ'
        ]
        s = [item for item in all_intervals if item != du[0]]
        das1 = random.choice(s)
        s.remove(das1)
        das2 = random.choice(s)
        s.remove(das2)
        das3 = random.choice(s)
        
        noidungcauhoi = ('''Hai đường biểu diễn đoạn thẳng của đại lượng $u$ (nét liền) và đại lượng $v$ (nét đứt) cùng xuất phát từ mốc $t = 1$ đến mốc $t = 4$ như hình dưới:%s Hai đường biểu diễn $u$ và $v$ cắt nhau tại một điểm nằm trong khoảng thời gian nào?''' % tikz_code)
        
        da_d = ('\\True ' + str(da))
        da_s1 = str(das1)
        da_s2 = str(das2)
        da_s3 = str(das3)
        
        list_1 = [da_d, da_s1, da_s2, da_s3]
        random.shuffle(list_1)
        
        loigiai = ('''Quan sát vị trí tương đối giữa hai đường biểu diễn:\\\\
- Tại $t = %s$: $u = %s < v = %s$ (đường $u$ nằm dưới đường $v$).\\\\
- Tại $t = %s$: $u = %s > v = %s$ (đường $u$ nằm trên đường $v$).\\\\
Do đó, trong khoảng thời gian từ $t = %s$ đến $t = %s$, hai đoạn thẳng biểu diễn $u$ và $v$ cắt nhau tại một điểm (thời điểm hai đại lượng có giá trị bằng nhau).''' % (
            t_a, u_vals[idx_cut], v_vals[idx_cut],
            t_b, u_vals[idx_cut + 1], v_vals[idx_cut + 1],
            t_a, t_b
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
