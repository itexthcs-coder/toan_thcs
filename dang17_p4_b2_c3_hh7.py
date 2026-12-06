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

def bt_dang17_p4_b2_c3_hh7(self):
    # Dạng 17: Ứng dụng thực tế - Quang học vật lý (Kính tiềm vọng)
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        ang_g = random.choice([40, 45, 50])
        ang_180_2g = 180 - 2 * ang_g
        
        noidungcauhoi = ('''Một chiếc kính tiềm vọng hoạt động dựa trên hai gương phẳng $G_1$ và $G_2$ đặt bên trong một ống gấp khúc. Tia sáng đi ngang theo tia $SA$ chiếu tới gương thứ nhất tại $A$ tạo với mặt gương một góc $%s^{\\circ}$, phản xạ theo đoạn $AB$ gặp gương thứ hai tại $B$ và phản xạ đi ngang theo tia $BM$ vào mắt người quan sát (biết theo định luật phản xạ ánh sáng, tia tới và tia phản xạ tạo với mặt gương hai góc bằng nhau). Hãy chứng minh rằng để tia sáng đi ra $BM$ song song với tia sáng đi vào $SA$ ($BM // SA$, hai tia nằm khác phía đối với $AB$) thì hai mặt gương phẳng $G_1$ và $G_2$ phải đặt song song với nhau ($G_1 // G_2$).\\\\
\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (S) at (0,3.2);
\\coordinate (A) at (2.2,3.2);
\\coordinate (B) at (2.2,0.8);
\\coordinate (M) at (4.8,0.8);
\\draw[line width=1pt] (S) node[left] {$S$} -- (A) -- (B) -- (M) node[right] {$M$};
\\draw[line width=1pt] (1.3,2.3)--(3.1,4.1) node[right] {$G_1$};
\\draw[line width=1pt] (1.3,-0.1)--(3.1,1.7) node[right] {$G_2$};
\\fill (A) circle (1pt) node[above left] {$A$};
\\fill (B) circle (1pt) node[below right] {$B$};
\\end{tikzpicture}
\\end{center}''' % (ang_g))
        
        loigiai = ('''Tại gương phẳng $G_1$ (đường thẳng $xy$ đi qua $A$), theo định luật phản xạ ánh sáng, góc tạo bởi tia tới $SA$ với mặt gương bằng góc tạo bởi tia phản xạ $AB$ với mặt gương và cùng bằng $%s^{\\circ}$:\\\\
$\\widehat{SAx} = \\widehat{BAy} = %s^{\\circ}$.\\\\
Vì điểm $A$ nằm trên mặt phẳng gương $xy$ nên tổng ba góc kề nhau tại $A$ bằng $180^{\\circ}$:\\\\
$\\widehat{SAB} = 180^{\\circ} - (\\widehat{SAx} + \\widehat{BAy}) = 180^{\\circ} - (%s^{\\circ} + %s^{\\circ}) = %s^{\\circ}$.\\\\
Để tia sáng đi ra $BM$ song song với tia sáng đi vào $SA$ ($BM // SA$, nằm ở hai phía của đường thẳng $AB$), thì cặp góc so le trong $\\widehat{ABM}$ và $\\widehat{SAB}$ phải bằng nhau:\\\\
$\\widehat{ABM} = \\widehat{SAB} = %s^{\\circ}$.\\\\
Tại gương phẳng $G_2$ (đường thẳng $uv$ đi qua $B$), theo định luật phản xạ ánh sáng ta có $\\widehat{ABu} = \\widehat{MBv}$, suy ra:\\\\
$\\widehat{ABu} = \\widehat{MBv} = \\dfrac{180^{\\circ} - \\widehat{ABM}}{2} = \\dfrac{180^{\\circ} - %s^{\\circ}}{2} = %s^{\\circ}$.\\\\
Xét hai đường thẳng $G_1$ ($xy$) và $G_2$ ($uv$) bị cắt bởi đường thẳng $AB$, ta có:\\\\
$\\widehat{BAy} = \\widehat{ABu} = %s^{\\circ}$.\\\\
Mà hai góc $\\widehat{BAy}$ và $\\widehat{ABu}$ nằm ở vị trí so le trong nên $G_1 // G_2$ (điều phải chứng minh).'''
                   % (ang_g, ang_g, ang_g, ang_g, ang_180_2g, ang_180_2g, ang_180_2g, ang_g, ang_g))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
