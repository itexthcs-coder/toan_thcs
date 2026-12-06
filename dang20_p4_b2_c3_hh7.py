# -*- coding: utf-8 -*-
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
from sympy.abc import x, y, z, t
from math import degrees
import openpyxl
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font
from openpyxl.utils import get_column_letter
from sympy import simplify, collect
from itertools import combinations
import itertools
from PyQt5.QtCore import QSettings
import time
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea
)
from PyQt5.QtGui import QPainter, QColor, QPen
from PyQt5.QtCore import Qt, QPropertyAnimation, pyqtProperty
from functools import wraps
from nacl.signing import VerifyKey
from nacl.encoding import HexEncoder
from nacl.exceptions import BadSignatureError
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from mpl_toolkits.mplot3d import Axes3D

def bt_dang20_p4_b2_c3_hh7(self):
    # Dạng 20: Ứng dụng thực tế - Trắc địa & Kiểm tra song song hai bờ kênh
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        ang_BAC = random.choice([62, 65, 68, 70, 72, 75])
        ang_ACD = 180 - ang_BAC
        
        noidungcauhoi = ('''Để kiểm tra xem hai bờ của một con kênh đào thẳng có song song với nhau hay không mà không cần bắc thước đo trực tiếp qua mặt nước, một nhóm học sinh cắm 4 cọc tiêu tại các điểm $A, B$ (trên bờ thứ nhất) và $C, D$ (trên bờ thứ hai) sao cho đường thẳng nối $A$ và $C$ cắt cả hai bờ. Nhóm đo được góc $\\widehat{BAC} = %s^{\\circ}$ và góc $\\widehat{ACD} = %s^{\\circ}$ (hai điểm $B$ và $D$ nằm ở hai phía khác nhau đối với đường thẳng $AC$). Dựa vào số liệu đo được, hãy kết luận hai bờ kênh có song song với nhau không và giải thích chi tiết.\\\\
\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (A) at (1.5,2.5);
\\coordinate (B) at (4.5,2.5);
\\coordinate (C) at (3.2,0.6);
\\coordinate (D) at (0.5,0.6);
\\draw[line width=1pt] (0,2.5)--(5.5,2.5);
\\draw[line width=1pt] (0,0.6)--(5.5,0.6);
\\draw[line width=1pt] (1.0,3.2)--(3.8,-0.2);
\\fill (A) circle (1pt) node[above right] {$A$};
\\fill (B) circle (1pt) node[above] {$B$};
\\fill (C) circle (1pt) node[below left] {$C$};
\\fill (D) circle (1pt) node[below] {$D$};
\\end{tikzpicture}
\\end{center}''' % (ang_BAC, ang_ACD))
        
        loigiai = ('''Mô hình hóa bờ kênh thứ nhất là đường thẳng $AB$, bờ kênh thứ hai là đường thẳng $CD$ và đường ngắm nối hai cọc tiêu là đường thẳng $AC$.\\\\
Gọi $Cx$ là tia đối của tia $CD$ (tia $Cx$ và tia $AB$ nằm cùng phía đối với đường thẳng $AC$).\\\\
Vì hai góc $\\widehat{ACx}$ và $\\widehat{ACD}$ là hai góc kề bù nên ta có:\\\\
$\\widehat{ACx} = 180^{\\circ} - \\widehat{ACD} = 180^{\\circ} - %s^{\\circ} = %s^{\\circ}$.\\\\
So sánh hai góc $\\widehat{BAC}$ và $\\widehat{ACx}$, ta thấy:\\\\
$\\widehat{BAC} = \\widehat{ACx} = %s^{\\circ}$.\\\\
Mà hai góc $\\widehat{BAC}$ và $\\widehat{ACx}$ nằm ở vị trí so le trong đối với hai đường thẳng $AB$ và $CD$ bị cắt bởi đường thẳng $AC$.\\\\
Theo dấu hiệu nhận biết hai đường thẳng song song, ta suy ra $AB // CD$.\\\\
Vậy hai bờ của con kênh đào song song với nhau.'''
                   % (ang_ACD, ang_BAC, ang_BAC))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
