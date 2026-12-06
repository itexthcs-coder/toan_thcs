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



def bt_dang15_p3_b2_c1_ds7(self):
    # Dạng 15: Tìm tọa độ điểm M trên đoạn AB trên trục số biết MA = 2 MB (có hình vẽ TikZ)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        while True:
            mau_b = 4
            tu_b = random.choice([1, 3])
            nguyen_b = random.randint(1, 5)
            b_val = Decimal(nguyen_b) + Decimal(tu_b) / Decimal(mau_b)
            
            # Chọn độ dài AB chia hết cho 3
            ab_len = Decimal(random.choice([3, 6, 9, 12]))
            a_val = b_val - ab_len
            mb_len = ab_len / Decimal(3)
            m_val = b_val - mb_len
            
            if a_val < 0 and m_val != 0:
                kq_str = str(int(m_val)) if m_val == int(m_val) else str(m_val.normalize()).replace('.', ',')
                if len(kq_str) <= 4:
                    break
        
        str_a = str(a_val.normalize()).replace('.', ',')
        str_b_hon = "%s\\dfrac{%s}{%s}" % (nguyen_b, tu_b, mau_b)
        str_b_dec = str(b_val.normalize()).replace('.', ',')
        
        tikz_code = (
            '''\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (A) at (0,0);
\\coordinate (B) at (6,0);
\\coordinate (M) at ($(A)!0.6667!(B)$);
\\draw[line width=1pt, ->] (-1,0) -- (7,0);
\\draw[line width=1pt] (A) -- (B);
\\fill (A) circle (1pt) node[above=2pt] {$A$} node[below=2pt] {$%s$};
\\fill (M) circle (1pt) node[above=2pt] {$M$} node[below=2pt] {$?$};
\\fill (B) circle (1pt) node[above=2pt] {$B$} node[below=2pt] {$%s$};
\\end{tikzpicture}
\\end{center}'''
            % (str_a, str_b_hon)
        )
        
        noidungcauhoi = (
            '''Trên trục số, điểm $A$ biểu diễn số hữu tỉ $%s$ và điểm $B$ biểu diễn số hữu tỉ $%s$ (như hình vẽ). Điểm $M$ nằm trên đoạn thẳng $AB$ sao cho khoảng cách từ $M$ đến $A$ gấp đôi khoảng cách từ $M$ đến $B$. Điểm $M$ biểu diễn số hữu tỉ nào?\\\\
            %s'''
            % (str_a, str_b_hon, tikz_code)
        )
        
        loigiai = (
            '''Đổi hỗn số $%s = %s$.\\\\
            Độ dài đoạn thẳng $AB$ trên trục số là:\\\\
            $AB = %s - \\left(%s\\right) = %s$.\\\\
            Vì điểm $M$ nằm trên đoạn thẳng $AB$ và $MA = 2MB$ nên đoạn thẳng $AB$ được chia thành $3$ phần bằng nhau, trong đó $MB$ chiếm $1$ phần:\\\\
            $MB = \\dfrac{1}{3} \\cdot %s = %s$.\\\\
            Vậy điểm $M$ biểu diễn số hữu tỉ là: $%s - %s = %s$.'''
            % (str_b_hon, str_b_dec, str_b_dec, str_a, int(ab_len),
               int(ab_len), int(mb_len), str_b_dec, int(mb_len), kq_str)
        )
        
        dapan = '\\shortans[0]{$%s$}\n' % kq_str

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
