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

def bt_dang19_p4_b2_c3_hh7(self):
    # Dạng 19: Ứng dụng thực tế - Quy hoạch giao thông đô thị
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        ang_nhanh = random.choice([30, 35, 40, 45, 50])
        ang_tu = 180 - ang_nhanh
        
        noidungcauhoi = ('''Tại một khu đô thị mới, đại lộ Hùng Vương ($d$) cắt hai tuyến phố song song là phố Hoa Sữa ($a$) và phố Bằng Lăng ($b$) lần lượt tại $A$ và $B$. Một con đường nhánh mới mở đi qua ngã tư $A$, tạo với đoạn đại lộ $AB$ một góc nhọn $\\widehat{BAz} = %s^{\\circ}$ (tia $Az$ nằm ở phía trong giữa hai tuyến phố). Để con đường nhánh $Az$ chạy song song với phố Bằng Lăng ($b$) và trùng phương với quy hoạch của phố Hoa Sữa ($a$), thì góc tù $\\widehat{xAB}$ tạo bởi đại lộ Hùng Vương và phố Hoa Sữa (nằm cùng phía với tia $Az$ đối với đường thẳng $AB$) phải bằng bao nhiêu độ? Hãy lập luận chi tiết.\\\\
\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (A) at (2.2,2.8);
\\coordinate (B) at (3.4,0.8);
\\coordinate (z) at (5.2,2.8);
\\draw[line width=1pt] (0,2.8) node[left] {$x$} -- (5.5,2.8) node[right] {$a$};
\\draw[line width=1pt] (0,0.8)--(5.5,0.8) node[right] {$b$};
\\draw[line width=1pt] (1.6,3.8)--(4.0,-0.2) node[right] {$d$};
\\fill (A) circle (1pt) node[above right] {$A$};
\\fill (B) circle (1pt) node[below left] {$B$};
\\node at (4.8,2.55) {$z$};
\\end{tikzpicture}
\\end{center}''' % (ang_nhanh))
        
        loigiai = ('''Theo quy hoạch, con đường nhánh $Az$ trùng với tuyến phố Hoa Sữa $a$ đi qua ngã tư $A$ và song song với tuyến phố Bằng Lăng $b$ ($Az // b$).\\\\
Xét đường thẳng $d$ (đại lộ Hùng Vương) cắt hai đường thẳng $Az$ và $b$ tại $A$ và $B$.\\\\
Gọi tia $By$ là một phần của tuyến phố Bằng Lăng $b$ nằm khác phía với tia $Az$ đối với đường thẳng $AB$. Khi đó $\\widehat{ABy}$ và $\\widehat{BAz}$ là hai góc so le trong.\\\\
Vì $Az // b$ nên $\\widehat{ABy} = \\widehat{BAz} = %s^{\\circ}$.\\\\
Tia $Ax$ của phố Hoa Sữa nằm đối diện với tia $Az$ qua điểm $A$ (hai tia $Ax$ và $Az$ đối nhau), nên hai góc $\\widehat{xAB}$ và $\\widehat{BAz}$ là hai góc kề bù:\\\\
$\\widehat{xAB} + \\widehat{BAz} = 180^{\\circ} \\Rightarrow \\widehat{xAB} = 180^{\\circ} - %s^{\\circ} = %s^{\\circ}$.\\\\
Vậy góc tù $\\widehat{xAB}$ tạo bởi đại lộ Hùng Vương và phố Hoa Sữa phải bằng $%s^{\\circ}$.'''
                   % (ang_nhanh, ang_nhanh, ang_tu, ang_tu))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
