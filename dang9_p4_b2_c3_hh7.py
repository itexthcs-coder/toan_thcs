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

def bt_dang9_p4_b2_c3_hh7(self):
    # Dạng 9: Kết hợp góc kề bù và dấu hiệu nhận biết song song
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        ang_O = random.choice([40, 45, 50, 55, 60, 65])
        ang_OAz = 180 - ang_O
        
        noidungcauhoi = ('''Cho góc $\\widehat{xOy} = %s^{\\circ}$. Trên tia $Ox$ lấy điểm $A$, trên tia đối của tia $Ox$ lấy điểm $C$. Qua $A$ vẽ tia $Az$ nằm trong góc $\\widehat{xOy}$ sao cho $\\widehat{OAz} = %s^{\\circ}$. Qua $C$ vẽ tia $Ct$ nằm cùng phía với tia $Oy$ đối với đường thẳng $Ox$ sao cho $\\widehat{xCt} = %s^{\\circ}$. Chứng minh $Az // Ct$.\\\\
\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (O) at (1.5,1.5);
\\coordinate (A) at (2.8,3.2);
\\coordinate (C) at (0.5,0.2);
\\coordinate (z) at (5.5,3.2);
\\coordinate (t) at (3.5,0.2);
\\draw[line width=1pt] (0,-0.45)--(3.5,4.11) node[above] {$x$};
\\draw[line width=1pt] (O)--(5.5,1.5) node[right] {$y$};
\\draw[line width=1pt] (A)--(z) node[right] {$z$};
\\draw[line width=1pt] (C)--(t) node[right] {$t$};
\\fill (O) circle (1pt) node[above left] {$O$};
\\fill (A) circle (1pt) node[left] {$A$};
\\fill (C) circle (1pt) node[left] {$C$};
\\end{tikzpicture}
\\end{center}''' % (ang_O, ang_OAz, ang_O))
        
        loigiai = ('''- Xét hai đường thẳng $Az$ và $Oy$ bị cắt bởi đường thẳng $Ox$:\\\\
Gọi $Ax'$ là tia đối của tia $AO$. Vì hai góc $\\widehat{x'Az}$ và $\\widehat{OAz}$ là hai góc kề bù nên:\\\\
$\\widehat{x'Az} = 180^{\\circ} - \\widehat{OAz} = 180^{\\circ} - %s^{\\circ} = %s^{\\circ}$.\\\\
Ta có $\\widehat{x'Az} = \\widehat{xOy} = %s^{\\circ}$. Mà hai góc này ở vị trí đồng vị đối với hai đường thẳng $Az$ và $Oy$ bị cắt bởi đường thẳng $Ox$ nên $Az // Oy$ (1).\\\\
- Xét hai đường thẳng $Ct$ và $Oy$ bị cắt bởi đường thẳng $Ox$:\\\\
Ta có $\\widehat{xCt} = \\widehat{xOy} = %s^{\\circ}$. Mà hai góc này ở vị trí đồng vị đối với hai đường thẳng $Ct$ và $Oy$ bị cắt bởi đường thẳng $Ox$ nên $Ct // Oy$ (2).\\\\
Từ (1) và (2), vì hai đường thẳng phân biệt $Az$ và $Ct$ cùng song song với đường thẳng $Oy$ nên $Az // Ct$ (điều phải chứng minh).'''
                   % (ang_OAz, ang_O, ang_O, ang_O))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
