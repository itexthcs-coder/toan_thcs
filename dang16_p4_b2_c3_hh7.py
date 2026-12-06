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

def bt_dang16_p4_b2_c3_hh7(self):
    # Dạng 16: Ứng dụng thực tế - Kỹ thuật lắp đặt đường ray tàu hỏa
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        ang_nhon = random.choice([48, 50, 52, 54, 56, 58])
        ang_tu = 180 - ang_nhon
        
        noidungcauhoi = ('''Khi lắp đặt một đoạn đường ray tàu hỏa thẳng gồm hai thanh ray thép $a$ và $b$ đặt trên các thanh tà vẹt bằng bê tông, một kỹ sư đo góc tạo bởi một thanh giằng chéo $c$ cắt qua hai thanh ray tại $A$ và $B$. Kết quả đo cho thấy thanh giằng chéo tạo với thanh ray thứ nhất một góc nhọn $\\widehat{A_1} = %s^{\\circ}$ và tạo với thanh ray thứ hai một góc tù $\\widehat{B_1} = %s^{\\circ}$ (hai góc $\\widehat{A_1}$ và $\\widehat{B_1}$ ở vị trí trong cùng phía). Hai thanh ray này có đảm bảo song song tiêu chuẩn không? Hãy giải thích bằng kiến thức hình học.\\\\
\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (A) at (2.0,2.5);
\\coordinate (B) at (3.5,0.8);
\\draw[line width=1pt] (0,2.5)--(5.5,2.5) node[right] {$a$};
\\draw[line width=1pt] (0,0.8)--(5.5,0.8) node[right] {$b$};
\\draw[line width=1pt] (1.3,3.3)--(4.2,0) node[right] {$c$};
\\fill (A) circle (1pt) node[above right] {$A$};
\\fill (B) circle (1pt) node[below left] {$B$};
\\end{tikzpicture}
\\end{center}''' % (ang_nhon, ang_tu))
        
        loigiai = ('''Mô hình hóa hai thanh ray thép là hai đường thẳng phân biệt $a$ và $b$, thanh giằng chéo là đường thẳng $c$ cắt $a$ và $b$ lần lượt tại $A$ và $B$.\\\\
Gọi $\\widehat{A_2}$ là góc kề bù với góc $\\widehat{A_1}$ trên đường thẳng $a$ (sao cho $\\widehat{A_2}$ và $\\widehat{B_1}$ ở vị trí so le trong).\\\\
Vì $\\widehat{A_1}$ và $\\widehat{A_2}$ là hai góc kề bù nên ta có:\\\\
$\\widehat{A_2} = 180^{\\circ} - \\widehat{A_1} = 180^{\\circ} - %s^{\\circ} = %s^{\\circ}$.\\\\
So sánh hai góc $\\widehat{A_2}$ và $\\widehat{B_1}$, ta thấy:\\\\
$\\widehat{A_2} = \\widehat{B_1} = %s^{\\circ}$.\\\\
Mà hai góc $\\widehat{A_2}$ và $\\widehat{B_1}$ nằm ở vị trí so le trong đối với hai đường thẳng $a$ và $b$ bị cắt bởi đường thẳng $c$.\\\\
Theo dấu hiệu nhận biết hai đường thẳng song song, ta suy ra $a // b$.\\\\
Vậy hai thanh ray này đảm bảo song song tiêu chuẩn.'''
                   % (ang_nhon, ang_tu, ang_tu))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
