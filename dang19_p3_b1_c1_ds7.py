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


def bt_dang19_p3_b1_c1_ds7(self):
    # Khai báo biến
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        p_nguyen = random.choice([2, 3, 4])
        p_tu = random.choice([1, 2, 3, 4])
        p_tp = round(p_nguyen + p_tu / 5, 1)
        
        q_tp = round(random.choice([3.2, 3.6, 4.4, 4.6, 5.2, 5.8]), 1)
        kc_pq = round(p_tp + q_tp, 1)
        
        if kc_pq == int(kc_pq):
            kq_str = str(int(kc_pq))
        else:
            kq_str = str(kc_pq).replace('.', ',')
            
        p_tp_str = str(p_tp).replace('.', ',')
        q_tp_str = str(q_tp).replace('.', ',')
        
        # Câu hỏi
        noidungcauhoi = ('''Trên trục số, điểm $P$ cách gốc $0$ một khoảng bằng $%s\\dfrac{%s}{5}$ đơn vị về phía bên trái, điểm $Q$ cách gốc $0$ một khoảng bằng $%s$ đơn vị về phía bên phải như hình vẽ dưới đây:\\\\
\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (P) at (-2.5,0);
\\coordinate (O) at (0,0);
\\coordinate (Q) at (3.2,0);
\\draw[line width=1pt, ->] (-4,0)--(4.5,0);
\\fill (P) circle (1pt) node[above] {$P$} node[below] {$-%s\\dfrac{%s}{5}$};
\\fill (O) circle (1pt) node[below] {$0$};
\\fill (Q) circle (1pt) node[above] {$Q$} node[below] {$%s$};
\\end{tikzpicture}
\\end{center}
Độ dài đoạn thẳng $PQ$ bằng bao nhiêu đơn vị?'''
                         % (p_nguyen, p_tu, q_tp_str, p_nguyen, p_tu, q_tp_str))
        
        # Đáp án
        dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))
        
        # Nội dung lời giải
        loigiai = ('''Đổi hỗn số $%s\\dfrac{%s}{5} = %s$.\\\\
Vì điểm $P$ nằm về phía bên trái gốc $0$ và cách gốc $0$ một khoảng $%s$ đơn vị nên điểm $P$ biểu diễn số hữu tỉ $-%s$.\\\\
Điểm $Q$ nằm về phía bên phải gốc $0$ và cách gốc $0$ một khoảng $%s$ đơn vị nên điểm $Q$ biểu diễn số hữu tỉ $%s$.\\\\
Độ dài đoạn thẳng $PQ$ bằng tổng khoảng cách từ $P$ đến $0$ và từ $0$ đến $Q$:\\\\
$PQ = %s + %s = %s$ (đơn vị).\\\\
Vậy độ dài đoạn thẳng $PQ$ bằng $%s$ đơn vị.'''
                   % (p_nguyen, p_tu, p_tp_str,
                      p_tp_str, p_tp_str,
                      q_tp_str, q_tp_str,
                      p_tp_str, q_tp_str, kq_str, kq_str))
    
    # Xuất câu hỏi với đáp án
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
