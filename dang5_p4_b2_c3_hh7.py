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

def bt_dang5_p4_b2_c3_hh7(self):
    # Dạng 5: Hai tia phân giác của cặp góc so le trong song song với nhau
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        ang_tcp1 = random.choice([60, 70, 80, 100, 110, 120])
        ang_tcp2 = 180 - ang_tcp1
        ang_slt = ang_tcp2
        ang_half = ang_slt // 2
        
        noidungcauhoi = ('''Cho hai đường thẳng $a$ và $b$ cắt đường thẳng $c$ lần lượt tại $A$ và $B$ sao cho tổng hai góc trong cùng phía bằng $180^{\\circ}$ (trong đó một góc trong cùng phía có số đo bằng $%s^{\\circ}$). Vẽ hai tia phân giác $Ax$ và $By$ của cặp góc so le trong tạo bởi $c$ với $a$ và $b$. Chứng minh rằng $Ax // By$.\\\\
\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (A) at (2.2,2.8);
\\coordinate (B) at (3.4,0.8);
\\coordinate (x) at (1.5,1.2);
\\coordinate (y) at (4.1,2.4);
\\draw[line width=1pt] (0,2.8)--(5.5,2.8) node[right] {$a$};
\\draw[line width=1pt] (0,0.8)--(5.5,0.8) node[right] {$b$};
\\draw[line width=1pt] (1.6,3.8)--(4.0,-0.2) node[right] {$c$};
\\draw[line width=1pt] (A)--(x) node[below] {$x$};
\\draw[line width=1pt] (B)--(y) node[above] {$y$};
\\fill (A) circle (1pt) node[above right] {$A$};
\\fill (B) circle (1pt) node[below left] {$B$};
\\end{tikzpicture}
\\end{center}''' % (ang_tcp1))
        
        loigiai = ('''Gọi hai góc trong cùng phía ở một phía của đường thẳng $c$ là $\\widehat{A_1}$ và $\\widehat{B_1}$ với $\\widehat{A_1} = %s^{\\circ}$.\\\\
Theo giả thiết, tổng hai góc trong cùng phía bằng $180^{\\circ}$ nên:\\\\
$\\widehat{A_1} + \\widehat{B_1} = 180^{\\circ} \\Rightarrow \\widehat{B_1} = 180^{\\circ} - %s^{\\circ} = %s^{\\circ}$.\\\\
Gọi $\\widehat{A_2}$ là góc kề bù với $\\widehat{A_1}$ (nằm ở phía bên kia của cát tuyến $c$), ta có:\\\\
$\\widehat{A_2} = 180^{\\circ} - \\widehat{A_1} = 180^{\\circ} - %s^{\\circ} = %s^{\\circ}$.\\\\
Khi đó, $\\widehat{A_2}$ và $\\widehat{B_1}$ là hai góc so le trong và $\\widehat{A_2} = \\widehat{B_1} = %s^{\\circ}$.\\\\
Vì $Ax$ là tia phân giác của góc $\\widehat{A_2}$ nên:\\\\
$\\widehat{xAB} = \\dfrac{\\widehat{A_2}}{2} = \\dfrac{%s^{\\circ}}{2} = %s^{\\circ}$.\\\\
Vì $By$ là tia phân giác của góc $\\widehat{B_1}$ nên:\\\\
$\\widehat{yBA} = \\dfrac{\\widehat{B_1}}{2} = \\dfrac{%s^{\\circ}}{2} = %s^{\\circ}$.\\\\
Suy ra $\\widehat{xAB} = \\widehat{yBA} = %s^{\\circ}$.\\\\
Mà hai góc $\\widehat{xAB}$ và $\\widehat{yBA}$ nằm ở vị trí so le trong đối với hai đường thẳng $Ax$ và $By$ bị cắt bởi đường thẳng $AB$.\\\\
Do đó $Ax // By$ (dấu hiệu nhận biết hai đường thẳng song song).'''
                   % (ang_tcp1, ang_tcp1, ang_tcp2, ang_tcp1, ang_slt, ang_slt, ang_slt, ang_half, ang_slt, ang_half, ang_half))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
