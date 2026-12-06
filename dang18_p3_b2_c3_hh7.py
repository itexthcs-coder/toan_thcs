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

def bt_dang18_p3_b2_c3_hh7(self):
    # Dạng 18 (Thực tế): Sai số góc đồng vị khi trượt êke vẽ bản vẽ kĩ thuật
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        goc_eke = random.choice([30, 60])
        sai_so = random.choice([1.5, 2.5, 3.5, 4.5, 5.5, 6.5, 7.5, 8.5])
        goc_lech = goc_eke - sai_so
        sai_so_str = str(sai_so).replace('.', ',')
        goc_lech_str = str(goc_lech).replace('.', ',')
        kq_str = sai_so_str
        
        hinh_ve = ('''\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (A) at (1.2,0);
\\coordinate (B) at (3.2,0);
\\draw[line width=1pt] (0,0) -- (5.5,0) node[below left] {Mép bàn};
\\draw[line width=1pt] (1.2,0) -- (2.6,2.42) node[above] {$d_1$};
\\draw[line width=1pt] (3.2,0) -- (4.75,2.32) node[above] {$d_2$};
\\fill (A) circle (1pt) node[below] {$A$};
\\fill (B) circle (1pt) node[below] {$B$};
\\end{tikzpicture}
\\end{center}''')

        noidungcauhoi = ('''Một họa viên kiến trúc dùng góc $%s^\\circ$ của chiếc êke đặt trượt dọc theo mép bàn thẳng nằm ngang để kẻ một đường thẳng nghiêng $d_1$, sau đó trượt êke dọc theo mép bàn để kẻ đường thẳng $d_2$ ở cùng phía với $d_1$. Do sơ suất ở lần kẻ thứ hai, chiếc êke bị xoay nhẹ nên đường thẳng $d_2$ tạo với mép bàn một góc đồng vị với góc $%s^\\circ$ của $d_1$ nhưng chỉ đo được $%s^\\circ$. Hỏi cần phải xoay đường thẳng $d_2$ thêm một góc tối thiểu bao nhiêu độ để $d_1 // d_2$?
%s''' % (goc_eke, goc_eke, goc_lech_str, hinh_ve))
        
        loigiai = ('''Mép bàn thẳng đóng vai trò là đường thẳng cắt hai đường thẳng $d_1$ và $d_2$.\\\\
Để hai đường thẳng $d_1$ và $d_2$ song song với nhau ($d_1 // d_2$) thì cặp góc đồng vị tạo bởi chúng với mép bàn phải bằng nhau và cùng bằng $%s^\\circ$.\\\\
Hiện tại, góc đồng vị của $d_2$ với mép bàn mới đo được $%s^\\circ$, nên góc cần phải xoay thêm tối thiểu để điều chỉnh $d_2$ về vị trí song song với $d_1$ là:\\\\
$%s^\\circ - %s^\\circ = %s^\\circ$.\\\\
Vậy cần xoay đường thẳng $d_2$ thêm $%s^\\circ$.''' % (goc_eke, goc_lech_str, goc_eke, goc_lech_str, kq_str, kq_str))
        
        dapan = '\\shortans[0]{$%s$}\n' % kq_str

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               str(dapan) +
               '\\loigiai{' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
