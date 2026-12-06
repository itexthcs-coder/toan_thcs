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

def bt_dang2_p4_b2_c3_hh7(self):
    # Dạng 2: Tia phân giác góc ngoài và dấu hiệu hai đường thẳng song song
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        ang_B = random.choice([50, 55, 60, 65, 70, 75])
        ang_C = ang_B
        ang_BAC = 180 - 2 * ang_B
        ang_DAC = 2 * ang_B
        
        noidungcauhoi = ('''Cho tam giác $ABC$ có $\\widehat{B} = %s^{\\circ}$, $\\widehat{C} = %s^{\\circ}$. Trên tia đối của tia $AB$ lấy điểm $D$. Vẽ tia phân giác $Ax$ của góc $\\widehat{DAC}$. Chứng minh rằng $Ax // BC$.\\\\
\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (B) at (0,0);
\\coordinate (C) at (4,0);
\\coordinate (A) at (2,2.2);
\\coordinate (D) at (3.2,3.52);
\\coordinate (x) at (5,2.2);
\\draw[line width=1pt] (B)--(C)--(A)--(D) (B)--(A)--(x);
\\fill (A) circle (1pt) node[left] {$A$};
\\fill (B) circle (1pt) node[below left] {$B$};
\\fill (C) circle (1pt) node[below right] {$C$};
\\fill (D) circle (1pt) node[above] {$D$};
\\fill (x) circle (1pt) node[right] {$x$};
\\end{tikzpicture}
\\end{center}''' % (ang_B, ang_C))
        
        loigiai = ('''Xét tam giác $ABC$, theo định lí tổng ba góc của một tam giác ta có:\\\\
$\\widehat{BAC} + \\widehat{B} + \\widehat{C} = 180^{\\circ} \\Rightarrow \\widehat{BAC} = 180^{\\circ} - (%s^{\\circ} + %s^{\\circ}) = %s^{\\circ}$.\\\\
Vì điểm $D$ nằm trên tia đối của tia $AB$ nên hai góc $\\widehat{BAC}$ và $\\widehat{DAC}$ là hai góc kề bù:\\\\
$\\widehat{BAC} + \\widehat{DAC} = 180^{\\circ} \\Rightarrow \\widehat{DAC} = 180^{\\circ} - %s^{\\circ} = %s^{\\circ}$.\\\\
Vì $Ax$ là tia phân giác của góc $\\widehat{DAC}$ nên:\\\\
$\\widehat{DAx} = \\widehat{xAC} = \\dfrac{\\widehat{DAC}}{2} = \\dfrac{%s^{\\circ}}{2} = %s^{\\circ}$.\\\\
Ta thấy $\\widehat{DAx} = \\widehat{B} = %s^{\\circ}$.\\\\
Mà hai góc $\\widehat{DAx}$ và $\\widehat{B}$ ở vị trí đồng vị đối với hai đường thẳng $Ax$ và $BC$ bị cắt bởi đường thẳng $BD$.\\\\
Do đó $Ax // BC$ (dấu hiệu nhận biết hai đường thẳng song song).'''
                   % (ang_B, ang_C, ang_BAC, ang_BAC, ang_DAC, ang_DAC, ang_B, ang_B))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
