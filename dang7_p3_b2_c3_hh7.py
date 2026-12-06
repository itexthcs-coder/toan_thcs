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

def bt_dang7_p3_b2_c3_hh7(self):
    # Dạng 7: Kết hợp tính chất tia phân giác và dấu hiệu nhận biết hai đường thẳng song song
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        goc_lon = random.choice([84, 92, 96, 104, 108, 112, 116, 124, 128, 132])
        goc_nua = goc_lon // 2
        kq_str = str(goc_nua)
        
        hinh_ve = ('''\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (M) at (2,2.2);
\\coordinate (N) at (2.8,0);
\\coordinate (a1) at (0,2.2);
\\coordinate (a2) at (5,2.2);
\\coordinate (b1) at (0,0);
\\coordinate (b2) at (5,0);
\\coordinate (c1) at (1.6,3.3);
\\coordinate (c2) at (3.2,-1.1);
\\coordinate (t) at (4.4,1.2);
\\draw[line width=1pt] (a1) node[above right] {$a$} -- (a2) node[above left] {$x$};
\\draw[line width=1pt] (b1) node[below right] {$b$} -- (b2) node[below left] {$y$};
\\draw[line width=1pt] (c1) node[right] {$c$} -- (c2);
\\draw[line width=1pt, dashed] (M)--(t) node[right] {$t$};
\\fill (M) circle (1pt) node[above right] {$M$};
\\fill (N) circle (1pt) node[below left] {$N$};
\\end{tikzpicture}
\\end{center}''')

        noidungcauhoi = ('''Cho đường thẳng $c$ cắt hai đường thẳng $a$ và $b$ lần lượt tại $M$ và $N$. Trên cùng một nửa mặt phẳng bờ $c$, gọi $Mx$ là một tia thuộc đường thẳng $a$ và $Ny$ là một tia thuộc đường thẳng $b$ sao cho $\\widehat{xMN} = %s^\\circ$. Kẻ tia phân giác $Mt$ của góc $\\widehat{xMN}$. Muốn $a // b$ thì góc đồng vị $\\widehat{yNc}$ phải lớn hơn góc $\\widehat{tMN}$ bao nhiêu độ?
%s''' % (goc_lon, hinh_ve))
        
        loigiai = ('''Vì $Mt$ là tia phân giác của góc $\\widehat{xMN}$ nên:\\\\
$\\widehat{tMN} = \\dfrac{\\widehat{xMN}}{2} = \\dfrac{%s^\\circ}{2} = %s^\\circ$.\\\\
Mặt khác, hai góc $\\widehat{xMN}$ và $\\widehat{yNc}$ nằm ở vị trí đồng vị nên để hai đường thẳng $a$ và $b$ song song với nhau ($a // b$) thì:\\\\
$\\widehat{yNc} = \\widehat{xMN} = %s^\\circ$.\\\\
Khi đó, hiệu số đo giữa góc $\\widehat{yNc}$ và góc $\\widehat{tMN}$ là:\\\\
$\\widehat{yNc} - \\widehat{tMN} = %s^\\circ - %s^\\circ = %s^\\circ$.\\\\
Vậy góc $\\widehat{yNc}$ phải lớn hơn góc $\\widehat{tMN}$ là $%s^\\circ$.''' % (goc_lon, goc_nua, goc_lon, goc_lon, goc_nua, goc_nua, goc_nua))
        
        dapan = '\\shortans[0]{$%s$}\n' % kq_str

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               str(dapan) +
               '\\loigiai{' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
