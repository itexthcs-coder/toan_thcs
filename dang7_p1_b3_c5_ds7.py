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

def bt_dang7_p1_b3_c5_ds7(self):
    # Dạng 7: Chuyển đổi dữ liệu từ biểu đồ đoạn thẳng sang bảng thống kê
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        vals = random.sample(range(3, 18), 4)
        y_coords = [round(v / 5.0, 2) for v in vals]
        
        tikz_code = ('''\\begin{center}
\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\draw[line width=1pt, ->] (0,0) -- (5,0) node[below] {$t$};
\\draw[line width=1pt, ->] (0,0) -- (0,3.8) node[left] {$y$};
\\coordinate (A) at (1,%s);
\\coordinate (B) at (2,%s);
\\coordinate (C) at (3,%s);
\\coordinate (D) at (4,%s);
\\draw[line width=1pt] (A)--(B)--(C)--(D);
\\fill (A) circle (1pt) node[above] {$A(1;%s)$};
\\fill (B) circle (1pt) node[above] {$B(2;%s)$};
\\fill (C) circle (1pt) node[above] {$C(3;%s)$};
\\fill (D) circle (1pt) node[above] {$D(4;%s)$};
\\foreach \\x in {1,2,3,4} {
    \\draw[line width=1pt] (\\x,-0.08) -- (\\x,0.08) node[below=4pt] {$\\x$};
}
\\end{tikzpicture}
\\end{center}''' % (y_coords[0], y_coords[1], y_coords[2], y_coords[3],
                      vals[0], vals[1], vals[2], vals[3]))

        def make_table(row_t, row_y):
            return ('''\\begin{tabular}{|c|c|c|c|c|} \\hline $t$ & $%s$ & $%s$ & $%s$ & $%s$ \\\\ \\hline $y$ & $%s$ & $%s$ & $%s$ & $%s$ \\\\ \\hline \\end{tabular}''' % (
                row_t[0], row_t[1], row_t[2], row_t[3],
                row_y[0], row_y[1], row_y[2], row_y[3]
            ))

        t_std = [1, 2, 3, 4]
        bang_dung = make_table(t_std, vals)
        bang_sai1 = make_table(t_std, [vals[0], vals[2], vals[1], vals[3]])
        bang_sai2 = make_table(vals, t_std)
        bang_sai3 = make_table(t_std, [vals[3], vals[2], vals[1], vals[0]])

        du = [bang_dung]
        da = random.choice(du)
        s = [bang_sai1, bang_sai2, bang_sai3]
        das1 = random.choice(s)
        s.remove(das1)
        das2 = random.choice(s)
        s.remove(das2)
        das3 = random.choice(s)
        
        noidungcauhoi = ('''Đường gấp khúc của một biểu đồ đoạn thẳng đi qua lần lượt các điểm $A(1; %s)$, $B(2; %s)$, $C(3; %s)$, $D(4; %s)$ như hình vẽ:%s Bảng số liệu nào sau đây tương ứng đúng với biểu đồ đó?''' % (
            vals[0], vals[1], vals[2], vals[3], tikz_code
        ))
        
        da_d = ('\\True ' + str(da))
        da_s1 = str(das1)
        da_s2 = str(das2)
        da_s3 = str(das3)
        
        list_1 = [da_d, da_s1, da_s2, da_s3]
        random.shuffle(list_1)
        
        loigiai = ('''Mỗi điểm $(t; y)$ trên biểu đồ cho biết tại mốc thời gian $t$ thì đại lượng nhận giá trị $y$.\\\\
- Điểm $A(1; %s)$ ứng với $t = 1, y = %s$.\\\\
- Điểm $B(2; %s)$ ứng với $t = 2, y = %s$.\\\\
- Điểm $C(3; %s)$ ứng với $t = 3, y = %s$.\\\\
- Điểm $D(4; %s)$ ứng với $t = 4, y = %s$.\\\\
Do đó bảng thống kê tương ứng đúng là: %s''' % (
            vals[0], vals[0], vals[1], vals[1], vals[2], vals[2], vals[3], vals[3], bang_dung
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
