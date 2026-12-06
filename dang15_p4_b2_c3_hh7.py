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

def bt_dang15_p4_b2_c3_hh7(self):
    # Dạng 15: Hai tia phân giác của hai góc đồng vị song song với nhau
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        ang_dv = random.choice([64, 72, 80, 84, 96, 108])
        ang_half = ang_dv // 2
        
        noidungcauhoi = ('''Đường thẳng $c$ cắt hai đường thẳng $a, b$ tại $A, B$ sao cho hai góc đồng vị $\\widehat{zAx}$ và $\\widehat{ABy}$ cùng bằng $%s^{\\circ}$ (với các tia $Ax, By$ nằm cùng phía đối với đường thẳng $c$, tia $Az$ nằm trên đường thẳng $c$ không chứa $B$). Gọi $Am$ và $Bn$ lần lượt là tia phân giác của hai góc đồng vị $\\widehat{zAx}$ và $\\widehat{ABy}$. Chứng minh rằng $Am // Bn$.\\\\
\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (A) at (2.2,2.5);
\\coordinate (B) at (3.2,0.8);
\\coordinate (m) at (4.5,3.7);
\\coordinate (n) at (5.5,2.0);
\\draw[line width=1pt] (0,2.5)--(5.5,2.5) node[right] {$a$};
\\draw[line width=1pt] (0,0.8)--(5.5,0.8) node[right] {$b$};
\\draw[line width=1pt] (1.6,3.5) node[above] {$z$} -- (3.8,-0.2) node[right] {$c$};
\\draw[line width=1pt] (A)--(m) node[right] {$m$};
\\draw[line width=1pt] (B)--(n) node[right] {$n$};
\\fill (A) circle (1pt) node[below left] {$A$};
\\fill (B) circle (1pt) node[below left] {$B$};
\\node at (5.2,2.7) {$x$};
\\node at (5.2,1.0) {$y$};
\\end{tikzpicture}
\\end{center}''' % (ang_dv))
        
        loigiai = ('''Vì $Am$ là tia phân giác của góc $\\widehat{zAx}$ nên ta có:\\\\
$\\widehat{zAm} = \\dfrac{\\widehat{zAx}}{2} = \\dfrac{%s^{\\circ}}{2} = %s^{\\circ}$.\\\\
Vì $Bn$ là tia phân giác của góc $\\widehat{ABy}$ nên ta có:\\\\
$\\widehat{ABn} = \\dfrac{\\widehat{ABy}}{2} = \\dfrac{%s^{\\circ}}{2} = %s^{\\circ}$.\\\\
Suy ra $\\widehat{zAm} = \\widehat{ABn} = %s^{\\circ}$.\\\\
Mặt khác, vì hai tia $Ax$ và $By$ nằm cùng phía đối với đường thẳng $c$, nên hai tia phân giác $Am$ và $Bn$ cũng nằm cùng phía đối với đường thẳng $c$.\\\\
Do đó, hai góc $\\widehat{zAm}$ và $\\widehat{ABn}$ nằm ở vị trí đồng vị đối với hai đường thẳng $Am$ và $Bn$ bị cắt bởi đường thẳng $c$.\\\\
Vậy $Am // Bn$ (dấu hiệu nhận biết hai đường thẳng song song).'''
                   % (ang_dv, ang_half, ang_dv, ang_half, ang_half))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
