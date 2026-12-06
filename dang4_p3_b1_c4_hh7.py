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

def bt_dang4_p3_b1_c4_hh7(self):
    # Dạng 4: Góc tạo bởi hai tia phân giác của hai góc ngoài tam giác
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        goc_d = random.choice([30, 40, 44, 50, 56, 60, 64, 70, 80, 86])
        tong_ef = 180 - goc_d
        tong_ngoai = 180 + goc_d
        nua_ngoai = tong_ngoai // 2
        goc_ekf = 180 - nua_ngoai
        kq_str = str(goc_ekf)

        noidungcauhoi = ('''Cho tam giác $DEF$ có $\\widehat{D} = %s^\\circ$. Hai tia phân giác của hai góc ngoài tại đỉnh $E$ và đỉnh $F$ cắt nhau tại $K$. Số đo góc $\\widehat{EKF}$ bằng bao nhiêu độ?
        \\begin{center}
        \\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
        \\coordinate (D) at (2.2,3.2);
        \\coordinate (E) at (1.0,1.4);
        \\coordinate (F) at (3.4,1.4);
        \\coordinate (Ex) at (0.1,0.14);
        \\coordinate (Fy) at (4.3,0.14);
        \\coordinate (K) at (2.2,-0.5);
        \\draw[line width=1pt] (D)--(Ex) (D)--(Fy) (E)--(F);
        \\draw[line width=1pt] (E)--(K)--(F);
        \\fill (D) circle (1pt) node[above] {$D$};
        \\fill (E) circle (1pt) node[left] {$E$};
        \\fill (F) circle (1pt) node[right] {$F$};
        \\fill (K) circle (1pt) node[below] {$K$};
        \\end{tikzpicture}
        \\end{center}''' % (goc_d))

        dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))

        loigiai = ('''Gọi $Dx, Dy$ lần lượt là các tia đối của tia $ED$ và tia $FD$.\\*
        Xét tam giác $DEF$, theo định lí tổng ba góc trong một tam giác ta có:
        $$\\widehat{DEF} + \\widehat{DFE} = 180^\\circ - \\widehat{D} = 180^\\circ - %s^\\circ = %s^\\circ.$$
        Vì $\\widehat{xEF}$ và $\\widehat{DEF}$ là hai góc kề bù nên $\\widehat{xEF} = 180^\\circ - \\widehat{DEF}$.\\*
        Vì $\\widehat{yFE}$ và $\\widehat{DFE}$ là hai góc kề bù nên $\\widehat{yFE} = 180^\\circ - \\widehat{DFE}$.\\*
        Do đó tổng hai góc ngoài tại đỉnh $E$ và đỉnh $F$ là:
        $$\\widehat{xEF} + \\widehat{yFE} = 360^\\circ - (\\widehat{DEF} + \\widehat{DFE}) = 360^\\circ - %s^\\circ = %s^\\circ.$$
        Vì $EK$ và $FK$ lần lượt là tia phân giác của $\\widehat{xEF}$ và $\\widehat{yFE}$ nên:
        $$\\widehat{KEF} + \\widehat{KFE} = \\dfrac{\\widehat{xEF} + \\widehat{yFE}}{2} = \\dfrac{%s^\\circ}{2} = %s^\\circ.$$
        Xét tam giác $KEF$ ta có:
        $$\\widehat{EKF} = 180^\\circ - (\\widehat{KEF} + \\widehat{KFE}) = 180^\\circ - %s^\\circ = %s^\\circ.$$
        Vậy số đo góc $\\widehat{EKF}$ bằng $%s^\\circ$.'''
        % (goc_d, tong_ef, tong_ef, tong_ngoai, tong_ngoai, nua_ngoai, nua_ngoai, goc_ekf, goc_ekf))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
