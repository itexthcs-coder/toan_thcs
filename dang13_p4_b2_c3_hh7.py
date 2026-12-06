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

def bt_dang13_p4_b2_c3_hh7(self):
    # Dạng 13: Chia góc trên nửa mặt phẳng và chứng minh song song
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        ang_xOz = random.choice([40, 45, 50, 55, 60])
        ang_yOt = random.choice([55, 60, 65, 70, 75])
        ang_zOt = 180 - ang_xOz - ang_yOt
        ang_OAm = 180 - ang_zOt
        
        noidungcauhoi = ('''Cho hai tia $Ox$ và $Oy$ đối nhau. Trên cùng một nửa mặt phẳng bờ $xy$, vẽ hai tia $Oz$ và $Ot$ sao cho $\\widehat{xOz} = %s^{\\circ}$, $\\widehat{yOt} = %s^{\\circ}$. Trên tia $Oz$ lấy điểm $A$, vẽ tia $Am$ nằm trong góc $\\widehat{zOy}$ sao cho $\\widehat{OAm} = %s^{\\circ}$. Chứng minh rằng $Am // Ot$.\\\\
\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (O) at (2.5,0);
\\coordinate (A) at (1.5,1.5);
\\coordinate (z) at (0.5,3.0);
\\coordinate (t) at (4.5,2.5);
\\coordinate (m) at (3.5,4.0);
\\draw[line width=1pt] (0,0) node[left] {$x$} -- (5.5,0) node[right] {$y$};
\\draw[line width=1pt] (O)--(z) node[above] {$z$};
\\draw[line width=1pt] (O)--(t) node[above] {$t$};
\\draw[line width=1pt] (A)--(m) node[above] {$m$};
\\fill (O) circle (1pt) node[below] {$O$};
\\fill (A) circle (1pt) node[left] {$A$};
\\end{tikzpicture}
\\end{center}''' % (ang_xOz, ang_yOt, ang_OAm))
        
        sum_xz_yt = ang_xOz + ang_yOt
        
        loigiai = ('''Vì hai tia $Ox$ và $Oy$ đối nhau nên $\\widehat{xOy} = 180^{\\circ}$.\\\\
Trên cùng một nửa mặt phẳng bờ $xy$, ta có $\\widehat{xOz} + \\widehat{yOt} = %s^{\\circ} + %s^{\\circ} = %s^{\\circ} < 180^{\\circ}$ nên tia $Oz$ và tia $Ot$ nằm giữa hai tia $Ox$ và $Oy$, đồng thời tia $Ot$ nằm trong góc $\\widehat{zOy}$.\\\\
Do đó:\\\\
$\\widehat{xOz} + \\widehat{zOt} + \\widehat{yOt} = 180^{\\circ} \\Rightarrow \\widehat{zOt} = 180^{\\circ} - (%s^{\\circ} + %s^{\\circ}) = %s^{\\circ}$.\\\\
Vì hai góc $\\widehat{zAm}$ và $\\widehat{OAm}$ là hai góc kề bù nên:\\\\
$\\widehat{zAm} = 180^{\\circ} - \\widehat{OAm} = 180^{\\circ} - %s^{\\circ} = %s^{\\circ}$.\\\\
Ta thấy $\\widehat{zAm} = \\widehat{zOt} = %s^{\\circ}$.\\\\
Mà hai góc $\\widehat{zAm}$ và $\\widehat{zOt}$ ở vị trí đồng vị đối với hai đường thẳng $Am$ và $Ot$ bị cắt bởi đường thẳng $Oz$.\\\\
Vậy $Am // Ot$ (dấu hiệu nhận biết hai đường thẳng song song).'''
                   % (ang_xOz, ang_yOt, sum_xz_yt, ang_xOz, ang_yOt, ang_zOt, ang_OAm, ang_zOt, ang_zOt))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
