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

def bt_dang10_p3_b1_c4_hh7(self):
    # Dạng 10: Vận dụng định lí góc ngoài tính góc ở đỉnh ngôi sao năm cánh
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        while True:
            gA = random.randint(28, 42)
            gB = random.randint(28, 42)
            gC = random.randint(28, 42)
            gD = random.randint(28, 42)
            gE = 180 - (gA + gB + gC + gD)
            if 25 <= gE <= 48:
                break
        tong_4 = gA + gB + gC + gD
        kq_str = str(gE)

        noidungcauhoi = ('''Cho hình ngôi sao năm cánh như hình vẽ bên dưới với số đo các góc ở bốn đỉnh nhọn là $\\widehat{A} = %s^\\circ$, $\\widehat{B} = %s^\\circ$, $\\widehat{C} = %s^\\circ$, $\\widehat{D} = %s^\\circ$. Số đo góc nhọn $\\widehat{E}$ bằng bao nhiêu độ?
        \\begin{center}
        \\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
        \\coordinate (A) at (0,2.2);
        \\coordinate (B) at (-2.1,0.7);
        \\coordinate (C) at (-1.3,-1.8);
        \\coordinate (D) at (1.3,-1.8);
        \\coordinate (E) at (2.1,0.7);
        \\coordinate (M) at (intersection of A--C and B--E);
        \\coordinate (N) at (intersection of A--D and B--E);
        \\draw[line width=1pt] (A)--(C)--(E)--(B)--(D)--cycle;
        \\fill (A) circle (1pt) node[above] {$A$};
        \\fill (B) circle (1pt) node[left] {$B$};
        \\fill (C) circle (1pt) node[below] {$C$};
        \\fill (D) circle (1pt) node[below] {$D$};
        \\fill (E) circle (1pt) node[right] {$E$};
        \\fill (M) circle (1pt) node[above left] {$M$};
        \\fill (N) circle (1pt) node[above right] {$N$};
        \\end{tikzpicture}
        \\end{center}''' % (gA, gB, gC, gD))

        dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))

        loigiai = ('''Gọi $M$ là giao điểm của $AC$ và $BE$, gọi $N$ là giao điểm của $AD$ và $BE$.\\*
        Xét tam giác $MCE$ có $\\widehat{AMN}$ là góc ngoài tại đỉnh $M$, nên theo định lí góc ngoài của tam giác ta có:
        $$\\widehat{AMN} = \\widehat{C} + \\widehat{E}.$$
        Xét tam giác $NBD$ có $\\widehat{ANM}$ là góc ngoài tại đỉnh $N$, nên theo định lí góc ngoài của tam giác ta có:
        $$\\widehat{ANM} = \\widehat{B} + \\widehat{D}.$$
        Xét tam giác $AMN$, theo định lí tổng ba góc trong một tam giác ta có:
        $$\\widehat{A} + \\widehat{AMN} + \\widehat{ANM} = 180^\\circ \\Rightarrow \\widehat{A} + \\widehat{B} + \\widehat{C} + \\widehat{D} + \\widehat{E} = 180^\\circ.$$
        Thay số đo các góc đã biết vào hệ thức trên ta được:
        $$%s^\\circ + %s^\\circ + %s^\\circ + %s^\\circ + \\widehat{E} = 180^\\circ$$
        $$%s^\\circ + \\widehat{E} = 180^\\circ \\Rightarrow \\widehat{E} = 180^\\circ - %s^\\circ = %s^\\circ.$$
        Vậy số đo góc nhọn $\\widehat{E}$ bằng $%s^\\circ$.'''
        % (gA, gB, gC, gD, tong_4, tong_4, gE, gE))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
