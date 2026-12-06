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

def bt_dang11_p4_b2_c3_hh7(self):
    # Dạng 11: Đường gấp khúc 4 đoạn - Kẻ đường phụ chứng minh song song
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        ang_B = random.choice([35, 40, 45, 50])
        ang_D = random.choice([110, 120, 125, 130])
        ang_C2 = 180 - ang_D
        ang_C = ang_B + ang_C2
        
        noidungcauhoi = ('''Cho năm điểm $A, B, C, D, E$ theo thứ tự tạo thành đường gấp khúc sao cho $\\widehat{B} = %s^{\\circ}$, $\\widehat{C} = %s^{\\circ}$, $\\widehat{D} = %s^{\\circ}$ (các đỉnh $B$ và $D$ nằm cùng phía đối với đường thẳng $AC$, đỉnh $C$ và $E$ nằm khác phía đối với đường thẳng $BD$). Chứng minh rằng $AB // DE$.\\\\
\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (A) at (4.5,3.5);
\\coordinate (B) at (1.0,3.5);
\\coordinate (C) at (3.0,1.8);
\\coordinate (D) at (1.5,0.2);
\\coordinate (E) at (4.8,0.2);
\\draw[line width=1pt] (A)--(B)--(C)--(D)--(E);
\\fill (A) circle (1pt) node[right] {$A$};
\\fill (B) circle (1pt) node[left] {$B$};
\\fill (C) circle (1pt) node[right] {$C$};
\\fill (D) circle (1pt) node[left] {$D$};
\\fill (E) circle (1pt) node[right] {$E$};
\\end{tikzpicture}
\\end{center}''' % (ang_B, ang_C, ang_D))
        
        loigiai = ('''Qua điểm $C$, kẻ tia $Cx$ nằm trong góc $\\widehat{BCD}$ sao cho $Cx // AB$ (tia $Cx$ và tia $BA$ nằm cùng phía đối với đường thẳng $BC$).\\\\
\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (A) at (4.5,3.5);
\\coordinate (B) at (1.0,3.5);
\\coordinate (C) at (3.0,1.8);
\\coordinate (D) at (1.5,0.2);
\\coordinate (E) at (4.8,0.2);
\\coordinate (x) at (5.0,1.8);
\\draw[line width=1pt] (A)--(B)--(C)--(D)--(E);
\\draw[line width=1pt, dashed] (C)--(x);
\\fill (A) circle (1pt) node[right] {$A$};
\\fill (B) circle (1pt) node[left] {$B$};
\\fill (C) circle (1pt) node[above right] {$C$};
\\fill (D) circle (1pt) node[left] {$D$};
\\fill (E) circle (1pt) node[right] {$E$};
\\fill (x) circle (1pt) node[right] {$x$};
\\end{tikzpicture}
\\end{center}
Vì $Cx // AB$ nên hai góc so le trong $\\widehat{BCx}$ và $\\widehat{ABC}$ bằng nhau:\\\\
$\\widehat{BCx} = \\widehat{ABC} = %s^{\\circ}$.\\\\
Vì tia $Cx$ nằm giữa hai tia $CB$ và $CD$ nên:\\\\
$\\widehat{BCx} + \\widehat{xCD} = \\widehat{BCD} \\Rightarrow \\widehat{xCD} = \\widehat{BCD} - \\widehat{BCx} = %s^{\\circ} - %s^{\\circ} = %s^{\\circ}$.\\\\
Xét hai đường thẳng $Cx$ và $DE$ bị cắt bởi đường thẳng $CD$, ta có tổng hai góc trong cùng phía:\\\\
$\\widehat{xCD} + \\widehat{CDE} = %s^{\\circ} + %s^{\\circ} = 180^{\\circ}$.\\\\
Suy ra $Cx // DE$.\\\\
Ta có $AB // Cx$ và $DE // Cx$ (hai đường thẳng phân biệt cùng song song với một đường thẳng thứ ba) nên $AB // DE$ (điều phải chứng minh).'''
                   % (ang_B, ang_C, ang_B, ang_C2, ang_C2, ang_D))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
