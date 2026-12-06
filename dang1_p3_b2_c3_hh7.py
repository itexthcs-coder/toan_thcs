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

def bt_dang1_p3_b2_c3_hh7(self):
    # Dạng 1: Tìm x dựa vào điều kiện cặp góc so le trong bằng nhau để hai đường thẳng song song
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        while True:
            a1 = random.randint(2, 6)
            a2 = random.randint(1, 5)
            if a1 != a2:
                x_val = random.randint(12, 38)
                b1 = random.randint(-30, 30)
                goc = a1 * x_val + b1
                b2 = goc - a2 * x_val
                if 30 <= goc <= 150 and b1 != 0 and b2 != 0:
                    break
        
        dau1 = '+' if b1 > 0 else '-'
        dau2 = '+' if b2 > 0 else '-'
        bt1 = '%sx %s %s' % (a1, dau1, abs(b1))
        bt2 = '%sx %s %s' % (a2, dau2, abs(b2))
        
        if a1 > a2:
            he_so_x = a1 - a2
            hang_so = b2 - b1
            buoc_chuyen = '%sx - %sx = %s %s %s' % (a1, a2, b2, '-' if b1 > 0 else '+', abs(b1))
        else:
            he_so_x = a2 - a1
            hang_so = b1 - b2
            buoc_chuyen = '%sx - %sx = %s %s %s' % (a2, a1, b1, '-' if b2 > 0 else '+', abs(b2))
            
        kq_str = str(x_val)
        
        hinh_ve = ('''\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (A) at (1.8,2);
\\coordinate (B) at (2.8,0);
\\coordinate (a1) at (0,2);
\\coordinate (a2) at (5,2);
\\coordinate (b1) at (0,0);
\\coordinate (b2) at (5,0);
\\coordinate (c1) at (1.3,3);
\\coordinate (c2) at (3.3,-1);
\\draw[line width=1pt] (a1)--(a2) node[above left] {$a$};
\\draw[line width=1pt] (b1)--(b2) node[below left] {$b$};
\\draw[line width=1pt] (c1)--(c2) node[right] {$c$};
\\fill (A) circle (1pt) node[above right] {$A$};
\\fill (B) circle (1pt) node[below left] {$B$};
\\node at (1.2,1.65) {$1$};
\\node at (3.35,0.35) {$3$};
\\end{tikzpicture}
\\end{center}''')

        noidungcauhoi = ('''Cho đường thẳng $c$ cắt hai đường thẳng $a$ và $b$ lần lượt tại $A$ và $B$ như hình vẽ. Biết cặp góc so le trong $\\widehat{A_1}$ và $\\widehat{B_3}$ có số đo lần lượt là $(%s)^\\circ$ và $(%s)^\\circ$. Tìm giá trị của $x$ để hai đường thẳng $a$ và $b$ song song với nhau.
%s''' % (bt1, bt2, hinh_ve))
        
        loigiai = ('''Để hai đường thẳng $a$ và $b$ song song với nhau ($a // b$) thì cặp góc so le trong tạo thành phải bằng nhau, tức là $\\widehat{A_1} = \\widehat{B_3}$.\\\\
Theo đề bài, ta có phương trình:\\\\
$%s = %s$\\\\
$%s$\\\\
$%sx = %s$\\\\
$x = %s$.\\\\
Kiểm tra lại: Khi $x = %s$ thì $\\widehat{A_1} = \\widehat{B_3} = %s^\\circ$ (thỏa mãn điều kiện góc nhọn hoặc góc tù).\\\\
Vậy giá trị cần tìm là $x = %s$.''' % (bt1, bt2, buoc_chuyen, he_so_x, hang_so, kq_str, kq_str, goc, kq_str))
        
        dapan = '\\shortans[0]{$%s$}\n' % kq_str

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               str(dapan) +
               '\\loigiai{' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
