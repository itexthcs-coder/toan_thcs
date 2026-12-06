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

def bt_dang3_p3_b2_c3_hh7(self):
    # Dạng 3: Tìm x dựa vào tổng hai góc trong cùng phía bằng 180 độ
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        while True:
            a1 = random.randint(2, 5)
            a2 = random.randint(2, 6)
            tong_a = a1 + a2
            x_val = random.randint(15, 35)
            b1 = random.randint(-20, 30)
            b2 = 180 - tong_a * x_val - b1
            goc1 = a1 * x_val + b1
            goc2 = a2 * x_val + b2
            if b1 != 0 and b2 != 0 and 30 <= goc1 <= 150 and 30 <= goc2 <= 150:
                break
        
        dau1 = '+' if b1 > 0 else '-'
        dau2 = '+' if b2 > 0 else '-'
        bt1 = '%sx %s %s' % (a1, dau1, abs(b1))
        bt2 = '%sx %s %s' % (a2, dau2, abs(b2))
        tong_b = b1 + b2
        dau_tong_b = '+' if tong_b > 0 else '-'
        ve_phai = 180 - tong_b
        kq_str = str(x_val)
        
        hinh_ve = ('''\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (M) at (2.2,2);
\\coordinate (N) at (2.8,0);
\\coordinate (u1) at (0,2);
\\coordinate (u2) at (5,2);
\\coordinate (v1) at (0,0);
\\coordinate (v2) at (5,0);
\\coordinate (d1) at (1.9,3);
\\coordinate (d2) at (3.1,-1);
\\draw[line width=1pt] (u1) node[above right] {$u$} -- (u2);
\\draw[line width=1pt] (v1) node[below right] {$v$} -- (v2);
\\draw[line width=1pt] (d1) node[right] {$d$} -- (d2);
\\fill (M) circle (1pt) node[above right] {$M$};
\\fill (N) circle (1pt) node[below left] {$N$};
\\node at (2.6,1.65) {$1$};
\\node at (3.1,0.35) {$2$};
\\end{tikzpicture}
\\end{center}''')

        noidungcauhoi = ('''Cho đường thẳng $d$ cắt hai đường thẳng $u$ và $v$ lần lượt tại $M$ và $N$ sao cho cặp góc trong cùng phía $\\widehat{M_1}$ và $\\widehat{N_2}$ có số đo lần lượt là $(%s)^\\circ$ và $(%s)^\\circ$. Xác định giá trị của $x$ để $u // v$.
%s''' % (bt1, bt2, hinh_ve))
        
        loigiai = ('''Để hai đường thẳng $u$ và $v$ song song với nhau ($u // v$) thì hai góc trong cùng phía phải bù nhau, tức là tổng số đo của chúng bằng $180^\\circ$.\\\\
Ta có:\\\\
$\\widehat{M_1} + \\widehat{N_2} = 180^\\circ$\\\\
$(%s) + (%s) = 180$\\\\
$%sx %s %s = 180$\\\\
$%sx = %s$\\\\
$x = %s$.\\\\
Kiểm tra lại: Với $x = %s$, ta có $\\widehat{M_1} = %s^\\circ$ và $\\widehat{N_2} = %s^\\circ$, tổng bằng $180^\\circ$ (thỏa mãn).\\\\
Vậy $x = %s$.''' % (bt1, bt2, tong_a, dau_tong_b, abs(tong_b), tong_a, ve_phai, kq_str, kq_str, goc1, goc2, kq_str))
        
        dapan = '\\shortans[0]{$%s$}\n' % kq_str

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               str(dapan) +
               '\\loigiai{' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
