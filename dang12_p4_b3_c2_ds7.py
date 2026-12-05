# -*- coding: utf-8 -*-
"""
Created on Wed Dec 18 17:27:56 2024

@author: Pham Ngoc Chien
"""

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

def bt_dang12_p4_b3_c2_ds7(self):
    # Dạng 12: Dựng điểm biểu diễn số vô tỉ dạng -sqrt(a^2 + b^2) trên trục số thực
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        a, b = random.choice([(2, 3), (1, 2), (1, 3), (2, 1)])
        c_sq = a * a + b * b
        
        tikz_code = ('''\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (O) at (0,0);
\\coordinate (E) at (2,0);
\\coordinate (F) at (2,1.5);
\\coordinate (M) at (-2.5,0);
\\draw[line width=1pt, ->] (-3.5,0)--(3.5,0) node[below] {$x$};
\\draw[line width=1pt] (O)--(E)--(F)--cycle;
\\draw[line width=1pt, dashed] (F) arc (36.87:180:2.5);
\\fill (O) circle (1pt) node[below] {$O$};
\\fill (E) circle (1pt) node[below] {$E$};
\\fill (F) circle (1pt) node[above right] {$F$};
\\fill (M) circle (1pt) node[below left] {$M$};
\\end{tikzpicture}
\\end{center}''')
        
        noidungcauhoi = ('''Biết rằng một tam giác vuông có hai cạnh góc vuông bằng $%s$ và $%s$ thì cạnh huyền của tam giác vuông đó có độ dài bằng $\\sqrt{%s}$. Hãy trình bày cách dựng điểm $M$ biểu diễn số thực $-\\sqrt{%s}$ trên trục số thực bằng thước thẳng và compa.'''
                         % (a, b, c_sq, c_sq))
                         
        loigiai = ('''Để dựng điểm $M$ biểu diễn số thực $-\\sqrt{%s}$ trên trục số thực, ta thực hiện theo các bước sau:\\\\
- Bước 1: Trên tia $Ox$ của trục số, lấy điểm $E$ sao cho $OE = %s$ (đơn vị).\\\\
- Bước 2: Qua điểm $E$, vẽ đường thẳng vuông góc với trục số và lấy trên đó điểm $F$ sao cho $EF = %s$ (đơn vị). Khi đó tam giác $OEF$ vuông tại $E$ có cạnh huyền $OF = \\sqrt{%s^2 + %s^2} = \\sqrt{%s}$.\\\\
- Bước 3: Dùng compa vẽ đường tròn tâm $O$, bán kính $OF = \\sqrt{%s}$. Đường tròn này cắt tia đối của tia $Ox$ (phần trục số nằm bên trái gốc $O$) tại điểm $M$.\\\\
Khi đó $OM = OF = \\sqrt{%s}$ và điểm $M$ nằm trước gốc $O$ nên điểm $M$ chính là điểm biểu diễn số thực $-\\sqrt{%s}$.
%s'''
                   % (c_sq, a, b, a, b, c_sq, c_sq, c_sq, c_sq, tikz_code))
                   
    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' +
               str(noidungcauhoi) +
               '\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
